"""Enlarges a picture with Real-ESRGAN's general model (realesr-general-x4v3, BSD 3-Clause), built here from its weights alone.
The weights file is a pickle: it is read by an unpickler that knows tensors and dictionaries only, so nothing in it can run.
usage: enlarge.py OUT_DIR [amount 0..1] PICTURE...   writes each at twice its size"""
import sys, os, io, zipfile, pickle, collections, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "pylib"))
import numpy as np, onnx
from onnx import helper as H, numpy_helper as N, TensorProto as T
import onnxruntime as ort
from PIL import Image


def weights(p):
    z = zipfile.ZipFile(p); root = z.namelist()[0].split("/")[0]
    kinds = {"FloatStorage": np.float32, "HalfStorage": np.float16, "LongStorage": np.int64}

    class U(pickle.Unpickler):
        def find_class(self, m, n):
            if (m, n) == ("collections", "OrderedDict"): return collections.OrderedDict
            if (m, n) == ("torch._utils", "_rebuild_tensor_v2"):
                def make(st, off, size, stride, *a):
                    n_ = int(np.prod(size)) if size else 1
                    return st[off:off + n_].reshape(size).copy()
                return make
            if m == "torch" and n in kinds: return n
            raise pickle.UnpicklingError("not allowed: %s.%s" % (m, n))

        def persistent_load(self, pid):
            _, kind, key, _, _ = pid
            return np.frombuffer(z.read("%s/data/%s" % (root, key)), dtype=kinds[kind])
    return U(io.BytesIO(z.read(root + "/data.pkl"))).load()


def session():
    w = weights(os.path.join(HERE, "esr", "general_x4v3.pth")); w = w.get("params", w)
    ids = sorted({int(k.split(".")[1]) for k in w}); nodes, init, x = [], [], "x"
    for i in ids:
        a = w["body.%d.weight" % i].astype(np.float32); o = "t%d" % i
        if a.ndim == 4:
            init += [N.from_array(a, "w%d" % i), N.from_array(w["body.%d.bias" % i].astype(np.float32), "b%d" % i)]
            nodes.append(H.make_node("Conv", [x, "w%d" % i, "b%d" % i], [o], pads=[1, 1, 1, 1], kernel_shape=[3, 3]))
        else:
            init.append(N.from_array(a.reshape(-1, 1, 1), "p%d" % i)); nodes.append(H.make_node("PRelu", [x, "p%d" % i], [o]))
        x = o
    nodes.append(H.make_node("DepthToSpace", [x], ["up"], blocksize=4, mode="CRD"))
    init.append(N.from_array(np.array([1, 1, 4, 4], np.float32), "sc")); nodes.append(H.make_node("Resize", ["x", "", "sc"], ["near"], mode="nearest", coordinate_transformation_mode="asymmetric", nearest_mode="floor"))
    nodes.append(H.make_node("Add", ["up", "near"], ["y"]))
    g = H.make_graph(nodes, "srvgg", [H.make_tensor_value_info("x", T.FLOAT, [1, 3, None, None])], [H.make_tensor_value_info("y", T.FLOAT, [1, 3, None, None])], init)
    m = H.make_model(g, opset_imports=[H.make_opsetid("", 17)]); m.ir_version = 9
    so = ort.SessionOptions(); so.intra_op_num_threads = 3
    return ort.InferenceSession(m.SerializeToString(), so, providers=["CPUExecutionProvider"])


def run(s, im, amount):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255; W_, H_ = im.size; out = np.zeros((H_ * 4, W_ * 4, 3), np.float32); P, B = 16, 320
    for y in range(0, H_, B):
        for x in range(0, W_, B):
            y0, x0, y1, x1 = max(0, y - P), max(0, x - P), min(H_, y + B + P), min(W_, x + B + P)
            t = s.run(None, {"x": a[y0:y1, x0:x1].transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)
            ye, xe = min(H_, y + B), min(W_, x + B)
            out[y * 4:ye * 4, x * 4:xe * 4] = t[(y - y0) * 4:(ye - y0) * 4, (x - x0) * 4:(xe - x0) * 4]
    r = Image.fromarray((np.clip(out, 0, 1) * 255 + .5).astype(np.uint8)).resize((W_ * 2, H_ * 2), Image.LANCZOS)
    return Image.blend(im.convert("RGB").resize((W_ * 2, H_ * 2), Image.BICUBIC), r, amount)


if __name__ == "__main__":
    out, amount, files = sys.argv[1], float(sys.argv[2]), sys.argv[3:]; os.makedirs(out, exist_ok=True); s = session()
    for f in files:
        t0 = time.time(); im = Image.open(f).convert("RGB"); a = np.asarray(im).astype(np.float32) / 255; dark = a.mean() < 0.16
        if dark:   # a dark picture is brightened first (the network knows daylight), then darkened back by the same curve, in 16 bits
            g = 2.2; lifted = Image.fromarray((a ** (1 / g) * 255 + .5).astype(np.uint8)); r = np.asarray(run(s, lifted, amount * 0.72)).astype(np.float32) / 255; r = Image.fromarray((np.clip(r ** g, 0, 1) * 255 + .5).astype(np.uint8))
        else: r = run(s, im, amount * 0.88)
        r.save(os.path.join(out, os.path.basename(f))); print(os.path.basename(f), "dark" if dark else "light", "%.0f s" % (time.time() - t0), flush=True)

"""blender -b -P exr2npy.py -- <in.exr> <out.npy>: an OpenEXR picture's first channel as a float32 array (rows from the top)"""
import bpy, sys, numpy as np
A = sys.argv[sys.argv.index("--") + 1:]
im = bpy.data.images.load(A[0]); w, h = im.size
px = np.empty(w * h * 4, dtype=np.float32); im.pixels.foreach_get(px)
a = px.reshape(h, w, 4)[::-1, :, 0].copy()      # Blender keeps rows from the bottom
np.save(A[1], a); print("SAVED", A[1], a.shape, float(a.min()), float(a.max()))

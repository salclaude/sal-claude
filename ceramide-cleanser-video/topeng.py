"""Topeng badan + botol untuk klip v5 (mediapipe selfie_multiclass). python3 topeng.py <v5.mp4> <model.tflite> <keluar.npy>"""
import sys, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src, model, out = sys.argv[1:4]
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=model), output_confidence_masks=True, output_category_mask=False))
cap = cv2.VideoCapture(src); M = []
while True:
    ok, f = cap.read()
    if not ok: break
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f[:, ::-1], cv2.COLOR_BGR2RGB)))
    M.append(((1 - r.confidence_masks[0].numpy_view().squeeze()) * 255).astype(np.uint8))
np.save(out, np.array(M)); seg.close()

"""Run torchvision NMS on Jittor tensors."""
import jittor as jt
from torchvision.ops import nms

boxes = jt.array([[0.0, 0.0, 10.0, 10.0], [1.0, 1.0, 11.0, 11.0], [20.0, 20.0, 30.0, 30.0]])
scores = jt.array([0.9, 0.8, 0.7])
print(nms(boxes, scores, 0.5).numpy())

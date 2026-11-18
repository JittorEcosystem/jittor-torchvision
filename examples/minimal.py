"""本仓最小接入示例：transforms 与检测算子走 Jittor 张量。

任务与验收范围见 support/tasks.json；本文件只是接入冒烟，未在设备上验证。
"""
import jittor as jt
from torchvision import transforms
from torchvision.ops import nms

pipeline = transforms.Compose([transforms.Resize((32, 32)), transforms.Normalize((0.5,), (0.5,))])
print(tuple(pipeline(jt.rand((3, 64, 64))).shape))
boxes = jt.array([[0.0, 0.0, 10.0, 10.0], [1.0, 1.0, 11.0, 11.0], [20.0, 20.0, 30.0, 30.0]])
print(nms(boxes, jt.array([0.9, 0.8, 0.7]), 0.5).numpy())

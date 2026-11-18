"""Apply an official torchvision transform pipeline to a Jittor image."""
import jittor as jt
from torchvision import transforms

pipeline = transforms.Compose([
    transforms.Resize((32, 32)),
    transforms.Normalize((0.5,), (0.5,)),
])
image = jt.rand((3, 64, 64))
print(tuple(pipeline(image).shape))

# Recipe: PyTorch device selection

Instead of hard-coding a device, centralize device selection in one helper.

```python
import os
import torch


def select_device() -> torch.device:
    name = os.environ.get("GPU_DEVICE", "cpu")
    return torch.device(name)
```

Then replace direct calls such as `tensor.cuda()` with:

```python
device = select_device()
tensor = tensor.to(device)
```

Benefits:

- Works on CPU-only CI.
- Allows switching backends through environment variables.
- Makes portability findings easier to fix.

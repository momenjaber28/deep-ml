import torch

def diff(a: torch.Tensor) -> torch.Tensor:
    """First-order difference; out[0]=a[0], out[i]=a[i]-a[i-1] (no torch.diff)."""
    # Your code here
    idx= torch.arange(0,a.shape[0])
    return a[idx]- torch.where(idx==0,0,a[idx-1])
    pass

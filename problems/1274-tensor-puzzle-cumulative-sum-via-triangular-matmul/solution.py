import torch

def cumsum(a: torch.Tensor) -> torch.Tensor:
    """Prefix sums via lower-triangular matmul (no torch.cumsum)."""
    # Your code here
    b= torch.arange(a.shape[0])
    return  (a @ (b>= b.reshape(-1,1)).to(a.dtype))
    pass

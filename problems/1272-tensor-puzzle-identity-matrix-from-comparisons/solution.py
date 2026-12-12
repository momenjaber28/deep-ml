import torch

def eye(n: int) -> torch.Tensor:
    """n x n identity via comparisons (no torch.eye)."""
    # Your code here
    a=torch.arange(n,dtype=torch.float64)[None]
    return (torch.where(a==a.reshape(-1,1),1.,0)).to(torch.float64)
    pass


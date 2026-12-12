import torch

def triu_ones(n: int) -> torch.Tensor:
    """Upper-triangular ones matrix via comparisons (no torch.triu)."""
    # Your code here
    a= torch.arange(n)[None]
    return torch.where(a>=a.reshape(-1,1),1,0).to(torch.float64)
    pass

import torch

def compress(g: torch.Tensor, v: torch.Tensor) -> torch.Tensor:
    """Keep values where g is True, packed left; pad right with zeros."""
    # Your code here
    pass
    dest = torch.cumsum(g, dim=0) - 1
    idx = torch.arange(v.shape[0])

    M = (dest.reshape(-1, 1) == idx) & g.reshape(-1, 1)

    return v @ M.to(v.dtype)

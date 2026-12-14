import torch

def bincount(a: torch.Tensor, n_bins: int) -> torch.Tensor:
    """Count occurrences of each integer 0..n_bins-1 (no torch.bincount)."""
    # Your code here
    out= torch.empty(a.shape[0])
    out = torch.zeros(n_bins)
    ones = torch.ones(a.shape, dtype=out.dtype)
    return out.scatter_add_(0,a,ones)
    pass

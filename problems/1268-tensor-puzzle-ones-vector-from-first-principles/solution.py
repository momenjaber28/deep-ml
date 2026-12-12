import torch

def ones(n: int) -> torch.Tensor:
    """Return a length-n float vector of ones without calling torch.ones."""
    # Your code here
    a= torch.tensor([1.0]).expand(n)
    return a
    pass

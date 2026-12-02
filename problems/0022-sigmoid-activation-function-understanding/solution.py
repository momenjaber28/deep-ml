import torch

def sigmoid(z: float) -> float:
    """
    Compute the sigmoid activation function.
    Input:
      - z: float or torch scalar tensor
    Returns:
      - sigmoid(z) as Python float rounded to 4 decimals.
    """
    # Your implementation here
    out= 1/(1+ torch.exp(torch.tensor(-z, dtype=torch.float32)) )

    return out.item()
    pass

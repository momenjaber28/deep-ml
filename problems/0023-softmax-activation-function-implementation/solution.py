import torch
import torch.nn.functional as F

def softmax(scores: list[float]) -> list[float]:
    """
    Compute the softmax activation function using PyTorch's built-in API.
    Input:
      - scores: list of floats (logits)
    Returns:
      - list of floats representing the softmax probabilities.
    """
    scores=torch.tensor(scores)
    # Your implementation here
    return (torch.exp(scores)/sum(torch.exp(scores))).tolist()
    pass

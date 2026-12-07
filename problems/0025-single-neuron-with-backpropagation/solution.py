
import torch
import torch.nn as nn

def train_neuron(features: torch.Tensor, labels: torch.Tensor, initial_weights: torch.Tensor, initial_bias: float, learning_rate: float, epochs: int) -> tuple[list[float], float, list[float]]:
    """
    Simulates a single neuron with sigmoid activation and trains it using
    backpropagation with MSE loss via SGD.

    Args:
        features: Input feature tensor of shape (n_samples, n_features)
        labels: Binary label tensor of shape (n_samples,)
        initial_weights: Initial weight tensor of shape (n_features,)
        initial_bias: Initial bias scalar
        learning_rate: Learning rate for SGD
        epochs: Number of training epochs

    Returns:
        Tuple of (updated_weights, updated_bias, mse_values) all rounded to 4 decimal places
    """

    mse_values=[]
    current_bias = torch.tensor(initial_bias,dtype=torch.float32,requires_grad=True)    
    current_weights = initial_weights.clone().detach().requires_grad_()
    
    # Your code here
    for i in range(epochs):
       
        z= features @ current_weights+ current_bias
    
        probabilities= torch.sigmoid(z)
        mse= ((probabilities-labels)**2).mean()

        mse.backward()
        with torch.no_grad():
            current_weights-= learning_rate* current_weights.grad
            current_bias-= learning_rate* current_bias.grad

            current_weights.grad.zero_()
            current_bias.grad.zero_()

        mse_values.append(mse.item())
    return (current_weights.tolist(),float(current_bias), mse_values)
    pass
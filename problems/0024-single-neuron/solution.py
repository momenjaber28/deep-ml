import math

def single_neuron_model(features, labels, weights, bias):
    z = [sum(f * w for f, w in zip(feature, weights)) + bias
         for feature in features]

    probabilities = [1 / (1 + math.exp(-v)) for v in z]

    mse = sum((p - y)**2 for p, y in zip(probabilities, labels)) / len(labels)

    return probabilities, mse
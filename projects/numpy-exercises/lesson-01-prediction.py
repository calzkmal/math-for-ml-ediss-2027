import numpy as np

def predict(x, weight, bias):
    x = np.asarray(x, dtype=float)
    return weight * x + bias

if __name__ == "__main__":
    x = np.array([2, 4, 6, 8, 10], dtype=float)
    y_hat = predict(x, weight=4, bias=50)
    print("Predictions:", y_hat)
    print("Mean prediction:", np.mean(y_hat))
    assert np.allclose(y_hat, [58, 66, 74, 82, 90])
    assert np.isclose(np.mean(y_hat), 74.0)

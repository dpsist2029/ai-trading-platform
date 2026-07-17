import torch
from torch import nn


class LSTMForecaster(nn.Module):
    def __init__(self, input_size: int, hidden_size: int = 64, layers: int = 2) -> None:
        super().__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, layers, batch_first=True)
        self.head = nn.Linear(hidden_size, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        output, _ = self.lstm(x)
        return self.head(output[:, -1, :])


class GRUForecaster(nn.Module):
    def __init__(self, input_size: int, hidden_size: int = 64, layers: int = 2) -> None:
        super().__init__()
        self.gru = nn.GRU(input_size, hidden_size, layers, batch_first=True)
        self.head = nn.Linear(hidden_size, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        output, _ = self.gru(x)
        return self.head(output[:, -1, :])

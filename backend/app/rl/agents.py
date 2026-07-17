from typing import Literal

from stable_baselines3 import A2C, DQN, PPO, SAC

AlgorithmName = Literal["PPO", "DQN", "SAC", "A2C"]


def build_agent(name: AlgorithmName, policy: str, env, **kwargs):
    registry = {"PPO": PPO, "DQN": DQN, "SAC": SAC, "A2C": A2C}
    return registry[name](policy, env, **kwargs)

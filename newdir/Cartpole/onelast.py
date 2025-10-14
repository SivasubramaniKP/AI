import gymnasium as gym
import random
import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
import time
from collections import deque

ENV_NAME = "CartPole-v1"
GAMMA = 0.99
LR = 0.01
MEMORY_SIZE = 10000
BATCH_SIZE = 64
EPSILON_START = 1
EPSILON_END = 0.01
EPSILON_DECAY = 0.95
TARGET_UPDATE = 10
NUM_EP = 200

class QNetwork(nn.Module):
    def __init__(self, state_size, action_size):
        super(QNetwork, self).__init__()
        self.fc1 = nn.Linear(state_size, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, action_size)
    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        return F.relu(self.fc3(x))

class ReplayMemory():
    def __init__(self, capacity):
        self.memory = deque(maxlen=capacity)
    def push(self, state, action, reward, next_state, done):
        self.memory.append((state, action, reward, next_state, done))
    def sample(self, sample_size = BATCH_SIZE):
        return random.sample(self.memory, sample_size)
    def __len__(self):
        return len(self.memory)

class DQNAgent:
    def __init__(self, state_size, action_size):
        self.state_size = state_size
        self.action_size = action_size
        self.model = QNetwork(state_size, action_size)
        self.target_model = QNetwork(state_size, action_size)
        self.memory = ReplayMemory(BATCH_SIZE)
        self.optimizer = optim.Adam(self.model.parameters(), lr=LR)
        self.epsilon = EPSILON_START
    def act(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, self.action_size - 1)

        state = torch.FloatTensor(state)
        with torch.no_grad():
            q_val = self.model(state)
        return q_val.argmax().item()
    def train(self):
        if len(self.memory) < BATCH_SIZE:
            return
        batch = self.memory.sample()
        state, action, reward, next_state, done = zip(*batch)
        states = torch.FloatTensor(state)
        actions = torch.LongTensor(action).unsqueeze(1)
        rewards = torch.LongTensor(reward).unsqueeze(1)
        next_states = torch.FloatTensor(next_state).unsqueeze(1)
        dones = torch.FloatTensor(done).unsqueeze(1)

        q_values = self.model(states).gather(1, actions)

        with torch.no_grad():
            q_next = self.target_model(next_states).max(0)[1].unsqueeze(1)
            q_target = rewards + ( 1 - dones ) * GAMMA * q_next
        loss = F.mse_loss(q_values, q_target)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

env = gym.make(ENV_NAME, render_mode="human")
agent = DQNAgent(4, 2)
for episode in range(NUM_EP):
    state, _ = env.reset()
    total_reward = 0
    done = False
    while not done:
        env.render()
        action = agent.act(state)
        next_state, reward, truncated, terminated, _  = env.step(action)
        done = terminated or truncated
        agent.memory.push(state, action, reward, next_state, done)
        state = next_state
        total_reward += reward
        agent.train()
        time.sleep(0.02)
        if agent.epsilon > EPSILON_END:
            agent.epsilon *= EPSILON_DECAY
        if episode % TARGET_UPDATE == 0:
            agent.target_model.load_state_dict(agent.model.state_dict())
    
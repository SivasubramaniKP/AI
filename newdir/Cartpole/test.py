import gymnasium as gym
import torch
import torch.optim as optim
import torch.nn as nn
import torch.nn.functional as F
import random
import numpy as np
import time
from collections import deque

ENV_NAME = "CartPole-v1"
GAMMA = 0.99
LR = 0.01
MEMORY_SIZE = 10000
BATCH_SIZE = 64
EPSILON_START = 1.0
EPSILON_END = 0.01
EPSILON_DECAY = 0.995
TARGET_UPDATE = 10
NUM_EPSIODES = 200

class QNetwork(nn.Module):
    def __init__(self, state_size, action_size):
        super(QNetwork, self).__init__()
        self.fc1 = nn.Linear(state_size, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, action_size)
    
    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        return self.fc3(x)

class ReplayMemory:
    def __init__(self, capacity):
        self.memory = deque(maxlen=capacity)
    def push(self, state, action, reward, next_state, done):
        self.memory.append((state, action, reward, next_state, done))
    def sample(self, batch_size):
        return random.sample(self.memory, batch_size)
    def __len__(self):
        return len(self.memory)

class DQNAgent:
    def __init__(self, state_size, action_size):
        self.state_size = state_size
        self.action_size = action_size
        self.memory = ReplayMemory(MEMORY_SIZE)
        self.model = QNetwork(state_size, action_size)
        self.target_model = QNetwork(state_size, action_size)
        self.optimizer = optim.Adam(self.model.parameters(), lr=LR)
        self.epsilon = EPSILON_START
    
    def act(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, self.action_size - 1)
        state = torch.FloatTensor(state)

        with torch.no_grad():
            q_values = self.model(state)
        return q_values.argmax().item()
    
    def train(self):
        if len(self.memory) < BATCH_SIZE:
            return

        batch = self.memory.sample(BATCH_SIZE)
        states, actions, rewards, next_states, dones = zip(*batch)
        states = torch.FloatTensor(states)
        actions = torch.LongTensor(actions).unsqueeze(1)
        rewards = torch.LongTensor(rewards).unsqueeze(1)
        next_states = torch.FloatTensor(next_states)
        dones = torch.LongTensor(dones).unsqueeze(1)

        q_values = self.model(states).gather(1, actions)

        with torch.no_grad():
            q_next = self.target_model(next_states).max(1)[0].unsqueeze(1)
            q_target = rewards + ( 1 - dones ) * GAMMA * q_next
        loss = F.mse_loss(q_values, q_target)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()


env = gym.make(ENV_NAME, render_mode="human")
state_size = env.observation_space.shape[0]
action_size = env.action_space.n
agent = DQNAgent(state_size, action_size)
for episode in range(NUM_EPSIODES):
    state, _ = env.reset()
    total_reward = 0
    done = False
    while not done:
        env.render()
        action = agent.act(state)
        next_step, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
        agent.memory.push(state, action, reward, next_step, done)
        state = next_step
        total_reward += reward
        agent.train()
        time.sleep(0.02)

        if agent.epsilon > EPSILON_END:
            agent.epsilon *= EPSILON_DECAY
        
        if episode % TARGET_UPDATE == 0:
            agent.target_model.load_state_dict(agent.model.state_dict())
        print(f"Episode {episode + 1} Reward {total_reward} EPSILON : {agent.epsilon:.2f}")
env.close()



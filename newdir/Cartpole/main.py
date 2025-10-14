"""
CartPole Reinforcement Learning with Deep Q-Network (DQN)
A complete implementation using PyTorch and Gymnasium
"""

import gymnasium as gym
import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
import random
import numpy as np
from collections import deque
import time

# =============================================================================
# HYPERPARAMETERS - These control the learning behavior
# =============================================================================

ENV_NAME = "CartPole-v1"      # The environment we're training in
GAMMA = 0.99                  # Discount factor: how much we value future rewards vs immediate rewards
LR = 0.001                    # Learning rate: how fast the neural network learns
MEMORY_SIZE = 10000           # Size of experience replay buffer
BATCH_SIZE = 64               # Number of experiences to learn from in each training step
EPSILON_START = 1.0           # Starting exploration rate (100% random actions)
EPSILON_END = 0.01            # Minimum exploration rate (1% random actions)
EPSILON_DECAY = 0.995         # How quickly exploration decreases each episode
TARGET_UPDATE = 10            # How often to update the target network (in episodes)
NUM_EPISODES = 200            # Total number of training episodes

# =============================================================================
# NEURAL NETWORK - The AI's "brain" that learns to make decisions
# =============================================================================

class QNetwork(nn.Module):
    """
    Deep Q-Network: A neural network that learns to estimate the value of actions
    Input: state (4 numbers) -> Output: Q-values for each action (2 numbers)
    """
    def __init__(self, state_size, action_size):
        super(QNetwork, self).__init__()
        # Three fully connected layers:
        self.fc1 = nn.Linear(state_size, 64)    # Input layer: 4 states -> 64 neurons
        self.fc2 = nn.Linear(64, 64)            # Hidden layer: 64 -> 64 neurons  
        self.fc3 = nn.Linear(64, action_size)   # Output layer: 64 -> 2 actions

    def forward(self, x):
        """
        Forward pass through the network
        x: input state (cart position, cart velocity, pole angle, pole velocity)
        returns: Q-values for LEFT and RIGHT actions
        """
        x = F.relu(self.fc1(x))  # ReLU activation for non-linearity
        x = F.relu(self.fc2(x))  # Another ReLU layer
        return self.fc3(x)       # Linear output (no activation) for Q-values

# =============================================================================
# REPLAY MEMORY - Stores past experiences for stable learning
# =============================================================================

class ReplayMemory:
    """
    Experience Replay Buffer: Stores (state, action, reward, next_state, done) tuples
    Why we need it:
    - Breaks correlation between consecutive experiences
    - Reuses past experiences for more efficient learning
    - Makes training more stable
    """
    def __init__(self, capacity):
        # Double-ended queue with fixed maximum size (oldest experiences are removed first)
        self.memory = deque(maxlen=capacity)

    def push(self, state, action, reward, next_state, done):
        """Store a new experience in memory"""
        self.memory.append((state, action, reward, next_state, done))

    def sample(self, batch_size):
        """Randomly sample a batch of experiences from memory"""
        return random.sample(self.memory, batch_size)

    def __len__(self):
        """Return current size of memory"""
        return len(self.memory)

# =============================================================================
# DQN AGENT - The main AI agent that interacts with the environment
# =============================================================================

class DQNAgent:
    """
    Deep Q-Network Agent: 
    - Learns which actions are best in which states
    - Uses exploration vs exploitation strategy
    - Maintains two networks for stable learning
    """
    def __init__(self, state_size, action_size):
        self.state_size = state_size    # Size of state space (4 for CartPole)
        self.action_size = action_size  # Size of action space (2 for CartPole)
        
        # Experience replay buffer
        self.memory = ReplayMemory(MEMORY_SIZE)
        
        # Main network - updated frequently
        self.model = QNetwork(state_size, action_size)
        
        # Target network - updated less frequently for stability
        self.target_model = QNetwork(state_size, action_size)
        
        # Optimizer for updating the main network
        self.optimizer = optim.Adam(self.model.parameters(), lr=LR)
        
        # Exploration rate (epsilon) - starts high, decreases over time
        self.epsilon = EPSILON_START
        
        # Initialize target network with same weights as main network
        self.update_target_network()

    def update_target_network(self):
        """Copy weights from main network to target network"""
        self.target_model.load_state_dict(self.model.state_dict())

    def act(self, state):
        """
        Choose an action using epsilon-greedy policy:
        - With probability epsilon: choose random action (EXPLORATION)
        - With probability 1-epsilon: choose best action (EXPLOITATION)
        """
        if random.random() < self.epsilon:
            # Exploration: random action to discover new strategies
            return random.randint(0, self.action_size - 1)
        else:
            # Exploitation: use neural network to choose best action
            state = torch.FloatTensor(state).unsqueeze(0)  # Convert to tensor
            with torch.no_grad():  # No need to compute gradients for inference
                q_values = self.model(state)  # Get Q-values for all actions
            return q_values.argmax().item()   # Return action with highest Q-value

    def train(self):
        """
        Train the neural network on a batch of experiences
        This is where the actual learning happens!
        """
        # Don't train if we don't have enough experiences
        if len(self.memory) < BATCH_SIZE:
            return

        # Sample random batch from replay memory
        batch = self.memory.sample(BATCH_SIZE)
        
        # Unzip the batch into separate arrays
        states, actions, rewards, next_states, dones = zip(*batch)
        
        # Convert to PyTorch tensors for GPU processing
        states = torch.FloatTensor(states)
        actions = torch.LongTensor(actions).unsqueeze(1)      # Shape: [64, 1]
        rewards = torch.FloatTensor(rewards).unsqueeze(1)     # Shape: [64, 1]  
        next_states = torch.FloatTensor(next_states)
        dones = torch.FloatTensor(dones).unsqueeze(1)         # Shape: [64, 1]

        # =====================================================================
        # Q-LEARNING UPDATE RULE:
        # Q(s,a) = Q(s,a) + α * [reward + γ * max_a' Q(s',a') - Q(s,a)]
        # =====================================================================
        
        # Current Q-values for the actions we actually took
        current_q_values = self.model(states).gather(1, actions)  # Shape: [64, 1]
        
        # Compute target Q-values using target network
        with torch.no_grad():  # No gradients for target computation
            # Maximum Q-value for next state (best future action)
            next_q_values = self.target_model(next_states).max(1)[0].unsqueeze(1)
            # If episode ended, no future rewards. Otherwise: reward + γ * max_future_q
            target_q_values = rewards + (1 - dones) * GAMMA * next_q_values

        # Compute loss between current Q-values and target Q-values
        loss = F.mse_loss(current_q_values, target_q_values)
        
        # Backpropagation: update the neural network
        self.optimizer.zero_grad()  # Clear previous gradients
        loss.backward()             # Compute gradients
        self.optimizer.step()       # Update weights

# =============================================================================
# MAIN TRAINING LOOP
# =============================================================================

def main():
    """Main training function"""
    
    # Create the CartPole environment
    # render_mode="human" shows the animation during training
    env = gym.make(ENV_NAME, render_mode="human")
    
    # Get environment dimensions
    state_size = env.observation_space.shape[0]  # 4 for CartPole
    action_size = env.action_space.n             # 2 for CartPole
    
    print(f"Training DQN on {ENV_NAME}")
    print(f"State size: {state_size}, Action size: {action_size}")
    print(f"Hyperparameters: LR={LR}, Gamma={GAMMA}, Epsilon decay={EPSILON_DECAY}")
    
    # Initialize the DQN agent
    agent = DQNAgent(state_size, action_size)
    
    # Training loop over episodes
    for episode in range(NUM_EPISODES):
        # Reset environment at start of each episode
        state, _ = env.reset()
        total_reward = 0
        done = False

        # Run one episode until completion
        while not done:
            # Agent chooses action based on current state
            action = agent.act(state)
            
            # Execute action in environment
            next_state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated  # Episode ends if pole falls or time limit reached

            # Store experience in replay memory
            agent.memory.push(state, action, reward, next_state, done)
            
            # Train the agent on a batch of experiences
            agent.train()

            # Move to next state
            state = next_state
            total_reward += reward

            # Small delay to make rendering visible to humans
            time.sleep(0.02)

        # =====================================================================
        # END OF EPISODE UPDATES
        # =====================================================================
        
        # Decrease exploration rate (but not below minimum)
        if agent.epsilon > EPSILON_END:
            agent.epsilon *= EPSILON_DECAY

        # Periodically update target network for stable learning
        if episode % TARGET_UPDATE == 0:
            agent.update_target_network()
            print(f"Target network updated at episode {episode + 1}")

        # Print progress
        print(f"Episode {episode + 1:3d}, "
              f"Reward: {total_reward:6.1f}, "
              f"Epsilon: {agent.epsilon:.3f}, "
              f"Memory: {len(agent.memory)}")

    # Close environment when training is complete
    env.close()
    print("Training completed!")

    # =========================================================================
    # SAVE THE TRAINED MODEL (optional)
    # =========================================================================
    torch.save(agent.model.state_dict(), "cartpole_dqn.pth")
    print("Model saved as 'cartpole_dqn.pth'")

if __name__ == "__main__":
    main()
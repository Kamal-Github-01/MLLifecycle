import numpy as np
import gym
from gym import spaces
import os
import pickle

class InventoryEnvironment(gym.Env):
    """Custom Environment for inventory management"""
    def __init__(self):
        super(InventoryEnvironment, self).__init__()
        
        # Define action and observation space
        # Actions: how much to order (discretized)
        self.action_space = spaces.Discrete(10)  # 0-9 units to order
        
        # Observation: current inventory, demand forecast, lead time, holding cost, stockout cost
        self.observation_space = spaces.Box(low=0, high=100, shape=(5,), dtype=np.float32)
        
        # Initialize state
        self.state = np.zeros(5)
        self.reset()
        
    def step(self, action):
        # Unpack state
        current_inventory, demand_forecast, lead_time, holding_cost, stockout_cost = self.state
        
        # Execute action (place order)
        order_quantity = action
        
        # Simulate demand (slightly randomized around forecast)
        actual_demand = max(0, np.random.normal(demand_forecast, demand_forecast * 0.1))
        
        # Update inventory
        new_inventory = current_inventory - actual_demand
        if new_inventory < 0:
            # Stockout occurred
            stockout_quantity = abs(new_inventory)
            new_inventory = 0
            reward = -stockout_quantity * stockout_cost
        else:
            # Holding cost for excess inventory
            reward = -new_inventory * holding_cost
        
        # Add ordered items after lead time (simplified)
        new_inventory += order_quantity
        
        # Update state with new values (simplified for demo)
        new_demand_forecast = max(0, demand_forecast + np.random.normal(0, 1))
        new_lead_time = max(1, lead_time + np.random.normal(0, 0.1))
        
        self.state = np.array([
            new_inventory, 
            new_demand_forecast, 
            new_lead_time, 
            holding_cost, 
            stockout_cost
        ])
        
        # Always False for continuing environment
        done = False
        
        return self.state, reward, done, {}
    
    def reset(self):
        # Reset state with some randomization
        self.state = np.array([
            np.random.randint(0, 20),  # current inventory
            np.random.randint(5, 15),  # demand forecast
            np.random.randint(1, 5),   # lead time
            0.1,                       # holding cost
            1.0                        # stockout cost
        ])
        return self.state

class InventoryManager:
    def __init__(self):
        self.env = InventoryEnvironment()
        self.model_path = 'models/inventory_policy.pkl'
        
        # For simplicity, we'll use a rule-based policy instead of a trained RL model
        # In a real application, you would train a model using algorithms like PPO or DQN
        self.policy = self.load_or_create_policy()
        
    def load_or_create_policy(self):
        """Load existing policy or create a new one"""
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                return pickle.load(f)
        else:
            # Create a simple rule-based policy
            # In a real application, this would be a trained RL model
            policy = {
                'reorder_point': 10,
                'order_quantity': 20,
                'safety_stock': 5
            }
            os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
            with open(self.model_path, 'wb') as f:
                pickle.dump(policy, f)
            return policy
    
    def get_action(self, data):
        """Determine optimal inventory action based on current state"""
        try:
            # Extract state from input data
            current_inventory = data.get('current_inventory', 0)
            demand_forecast = data.get('demand_forecast', 0)
            lead_time = data.get('lead_time', 1)
            holding_cost = data.get('holding_cost', 0.1)
            stockout_cost = data.get('stockout_cost', 1.0)
            
            # Calculate reorder point based on lead time and forecast
            dynamic_reorder_point = (demand_forecast * lead_time) + self.policy['safety_stock']
            
            # Determine action
            if current_inventory <= dynamic_reorder_point:
                # Need to reorder
                order_quantity = self.policy['order_quantity']
                action = "reorder"
            else:
                # Sufficient inventory
                order_quantity = 0
                action = "wait"
            
            return {
                'action': action,
                'order_quantity': int(order_quantity),
                'reorder_point': float(dynamic_reorder_point),
                'expected_demand': float(demand_forecast),
                'current_inventory': float(current_inventory),
                'lead_time': float(lead_time)
            }
        except Exception as e:
            return {'error': str(e)}
# RetailML - Business Intelligence Platform

RetailML is a comprehensive business intelligence platform that leverages various machine learning paradigms to optimize retail operations. The application demonstrates the practical implementation of supervised learning, unsupervised learning, reinforcement learning, and generative models in a real-time business context.

## Features

### 1. Sales Forecasting (Supervised Learning)
- Predicts future sales based on historical data and contextual factors
- Uses Random Forest Regression model
- Provides confidence scores and impact analysis

### 2. Customer Segmentation (Unsupervised Learning)
- Groups customers into meaningful segments based on behavior
- Uses K-means clustering algorithm
- Identifies high-value, loyal, potential, and at-risk customers

### 3. Inventory Optimization (Reinforcement Learning)
- Determines optimal inventory levels and reorder points
- Uses a reinforcement learning environment to simulate inventory dynamics
- Balances holding costs and stockout risks

### 4. Product Recommendations (Generative Models)
- Generates personalized product recommendations
- Uses embedding-based similarity matching
- Supports contextual filtering by category and price

## Technology Stack

- **Backend**: Flask, Python
- **Machine Learning**: scikit-learn, TensorFlow, PyTorch, Stable Baselines3
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **Real-time Communication**: Flask-SocketIO
- **Data Processing**: NumPy, Pandas

## Getting Started

### Prerequisites

- Python 3.8+
- pip package manager

### Installation

1. Clone the repository
2. Install dependencies:

-------------------------------------------------------------
          
# Explanation of generative.py

The `generative.py` file implements a product recommendation system using a simplified version of generative AI techniques. Here's a breakdown of how it works:

## ProductRecommender Class

This class is responsible for generating personalized product recommendations for users based on embeddings (vector representations) of both products and users.

### Key Components:

1. **Initialization (`__init__`)**: 
   - Sets up the model path and initializes empty dictionaries for product and user embeddings
   - Calls `load_or_create_embeddings()` to either load existing embeddings or create new ones

2. **Embedding Management**:
   - `load_or_create_embeddings()`: Checks if embeddings already exist and loads them, or creates new ones
   - `_create_sample_embeddings()`: Creates sample embeddings for demonstration purposes:
     - Generates 100 random product embeddings (32-dimensional vectors)
     - Generates 20 random user embeddings
     - Each product has attributes like category, name, and price
     - Each user has preferences for certain categories

3. **Similarity Calculation**:
   - `_similarity()`: Calculates cosine similarity between two vectors, which measures how similar they are

4. **Recommendation Generation**:
   - `generate()`: The main method that produces recommendations:
     - Takes user ID and optional context (like category filters or price limits)
     - Retrieves the user's embedding or creates a temporary one
     - Calculates similarity between the user and all products
     - Applies any context filters (category, price)
     - Returns the top 5 most relevant products sorted by similarity score

## How It Works in Practice

1. When a user requests recommendations, their embedding (representing their preferences) is compared to all product embeddings
2. Products with embeddings most similar to the user's are considered most relevant
3. Additional filters can be applied (e.g., only show products from a specific category)
4. The system returns the top 5 most relevant products

## Simplified Implementation Notes

This is a simplified implementation that:
- Uses random vectors instead of trained embeddings
- In a production system, these embeddings would be learned from user behavior data
- Uses cosine similarity as the matching algorithm
- Provides basic filtering capabilities

The code demonstrates the core concept of generative recommendation systems: representing users and items in the same vector space and finding items that are "close" to a user's preferences.
        
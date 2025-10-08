import numpy as np
import os
import json
import random

class ProductRecommender:
    def __init__(self):
        self.model_path = 'models/product_recommender.json'
        self.product_embeddings = {}
        self.user_embeddings = {}
        self.load_or_create_embeddings()
        
    def load_or_create_embeddings(self):
        """Load existing embeddings or create new ones"""
        if os.path.exists(self.model_path):
            with open(self.model_path, 'r') as f:
                data = json.load(f)
                self.product_embeddings = data.get('product_embeddings', {})
                self.user_embeddings = data.get('user_embeddings', {})
            print("Product recommender model loaded")
        else:
            print("Creating new product recommender model")
            # Create sample embeddings for demonstration
            self._create_sample_embeddings()
            
    def _create_sample_embeddings(self):
        """Create sample embeddings for demonstration"""
        # Sample product categories
        categories = ['electronics', 'clothing', 'home', 'beauty', 'sports']
        
        # Create product embeddings (in a real system, these would be learned)
        np.random.seed(42)
        for i in range(100):
            product_id = f"P{i:03d}"
            # Assign primary category
            primary_category = random.choice(categories)
            # Create embedding vector (simplified)
            embedding = np.random.rand(32)  # 32-dimensional embedding
            
            self.product_embeddings[product_id] = {
                'embedding': embedding.tolist(),
                'category': primary_category,
                'name': f"Product {i}",
                'price': round(random.uniform(10, 200), 2)
            }
        
        # Create user embeddings (in a real system, these would be learned)
        for i in range(20):
            user_id = f"U{i:03d}"
            # Create embedding vector (simplified)
            embedding = np.random.rand(32)  # 32-dimensional embedding
            
            self.user_embeddings[user_id] = {
                'embedding': embedding.tolist(),
                'preferences': random.sample(categories, k=2)
            }
        
        # Save embeddings
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        with open(self.model_path, 'w') as f:
            json.dump({
                'product_embeddings': self.product_embeddings,
                'user_embeddings': self.user_embeddings
            }, f)
    
    def _similarity(self, vec1, vec2):
        """Calculate cosine similarity between two vectors"""
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
    
    def generate(self, data):
        """Generate product recommendations based on user and context"""
        try:
            user_id = data.get('user_id')
            context = data.get('context', {})
            
            # If user exists, use their embedding
            if user_id in self.user_embeddings:
                user_embedding = self.user_embeddings[user_id]['embedding']
            else:
                # Create a temporary user embedding based on context
                user_embedding = np.random.rand(32).tolist()
            
            # Find similar products
            recommendations = []
            for product_id, product_data in self.product_embeddings.items():
                product_embedding = product_data['embedding']
                similarity = self._similarity(user_embedding, product_embedding)
                
                # Apply context filters if provided
                if context.get('category') and product_data['category'] != context['category']:
                    continue
                    
                if context.get('max_price') and product_data['price'] > context['max_price']:
                    continue
                
                recommendations.append({
                    'product_id': product_id,
                    'name': product_data['name'],
                    'category': product_data['category'],
                    'price': product_data['price'],
                    'relevance_score': float(similarity)
                })
            
            # Sort by relevance and return top recommendations
            recommendations.sort(key=lambda x: x['relevance_score'], reverse=True)
            return {
                'recommendations': recommendations[:5],
                'user_id': user_id,
                'context_applied': context
            }
        except Exception as e:
            return {'error': str(e)}
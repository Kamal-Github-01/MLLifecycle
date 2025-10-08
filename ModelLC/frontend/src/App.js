import React, { useState, useEffect } from 'react';
import { Container, Typography, Grid, Paper, Card, CardContent } from '@mui/material';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import io from 'socket.io-client';
import axios from 'axios';

const App = () => {
  const [socket, setSocket] = useState(null);
  const [models, setModels] = useState([]);
  const [metrics, setMetrics] = useState([]);
  const [trainingStatus, setTrainingStatus] = useState('idle');
  const [deploymentStatus, setDeploymentStatus] = useState('idle');

  useEffect(() => {
    // Connect to WebSocket
    const newSocket = io('ws://localhost:8000');
    setSocket(newSocket);

    newSocket.on('training_started', (data) => {
      setTrainingStatus('training');
      console.log('Training started:', data);
    });

    newSocket.on('training_completed', (data) => {
      setTrainingStatus('completed');
      console.log('Training completed:', data);
    });

    newSocket.on('deployment_started', (data) => {
      setDeploymentStatus('deploying');
      console.log('Deployment started:', data);
    });

    newSocket.on('deployment_completed', (data) => {
      setDeploymentStatus('deployed');
      console.log('Deployment completed:', data);
    });

    newSocket.on('monitoring_update', (data) => {
      setMetrics(prev => [...prev.slice(-99), data]);
    });

    return () => newSocket.close();
  }, []);

  const startTraining = async () => {
    try {
      const response = await axios.post('http://localhost:8000/api/training/start', {
        model_name: 'DemoModel',
        config: {
          model_type: 'random_forest',
          hyperparameters: {},
          validation_split: 0.2,
          test_split: 0.2
        }
      });
      console.log('Training response:', response.data);
    } catch (error) {
      console.error('Training error:', error);
    }
  };

  const deployModel = async (modelId) => {
    try {
      const response = await axios.post('http://localhost:8000/api/deployment/deploy', {
        model_id: modelId,
        environment: 'production'
      });
      console.log('Deployment response:', response.data);
    } catch (error) {
      console.error('Deployment error:', error);
    }
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h3" component="h1" gutterBottom>
        ML Model Lifecycle Dashboard
      </Typography>

      <Grid container spacing={3}>
        {/* Control Panel */}
        <Grid item xs={12} md={4}>
          <Paper sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Control Panel
            </Typography>
            <button onClick={startTraining} disabled={trainingStatus === 'training'}>
              Start Training
            </button>
            <div>Training Status: {trainingStatus}</div>
            <div>Deployment Status: {deploymentStatus}</div>
          </Paper>
        </Grid>

        {/* Metrics Chart */}
        <Grid item xs={12} md={8}>
          <Paper sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Real-time Metrics
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={metrics}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="timestamp" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Line type="monotone" dataKey="data.accuracy" stroke="#8884d8" name="Accuracy" />
                <Line type="monotone" dataKey="data.latency_ms" stroke="#82ca9d" name="Latency (ms)" />
              </LineChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        {/* Model List */}
        <Grid item xs={12}>
          <Paper sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Model Inventory
            </Typography>
            <Grid container spacing={2}>
              {models.map((model) => (
                <Grid item xs={12} sm={6} md={4} key={model.model_id}>
                  <Card>
                    <CardContent>
                      <Typography variant="h6">{model.model_name}</Typography>
                      <Typography>Status: {model.status}</Typography>
                      <Typography>Accuracy: {model.metrics.accuracy}</Typography>
                      <button 
                        onClick={() => deployModel(model.model_id)}
                        disabled={model.status !== 'trained'}
                      >
                        Deploy
                      </button>
                    </CardContent>
                  </Card>
                </Grid>
              ))}
            </Grid>
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
};

export default App;
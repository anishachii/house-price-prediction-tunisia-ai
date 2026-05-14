// src/App.js
import React, { useState } from 'react';
import { 
  Container, Typography, Grid, TextField, Button, 
  Paper, Table, TableBody, TableCell, TableContainer, TableHead, TableRow,
  FormControl, InputLabel, Select, MenuItem, Alert
} from '@mui/material';
import axios from 'axios';
import './App.css';

function App() {
  // Form state
  const [form, setForm] = useState({
    Area: 120.5,
    pieces: 5,
    room: 3,
    bathroom: 2,
    age: 10,
    garage: 1,
    garden: 1,
    concierge: 0,
    beach_view: 0,
    mountain_view: 0,
    pool: 1,
    elevator: 0,
    furnished: 1,
    equipped_kitchen: 1,
    central_heating: 1,
    air_conditioning: 1,
    location: 'Center',
    city: 'Tunis',
    governorate: 'Tunis',
    state: 'Tunis',
    luxury_score: 3
  });

  const [modelType, setModelType] = useState('xgb'); // XGB or RF
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);

  // Handle form input change
  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm({ ...form, [name]: isNaN(value) ? value : Number(value) });
  };

  // Handle model type change
  const handleModelChange = (e) => {
    setModelType(e.target.value);
    setResult(null); // Clear previous result
  };

  // Predict price
  const handlePredict = async () => {
    try {
      const url = `http://127.0.0.1:8000/predict/${modelType}`;
      const response = await axios.post(url, form);
      const price = response.data.predicted_price_tnd;
      setResult(price);

      // Save to history
      const newEntry = {
        model: modelType.toUpperCase(),
        price,
        ...form
      };
      setHistory([newEntry, ...history]);
    } catch (error) {
      console.error(error);
      setResult("Error: " + error.message);
    }
  };

  return (
    <Container maxWidth="lg" style={{ marginTop: '30px', marginBottom: '50px' }}>
      <Typography variant="h4" gutterBottom>🏠 House Price Prediction Dashboard</Typography>

      <FormControl fullWidth style={{ marginBottom: '20px' }}>
        <InputLabel>Model</InputLabel>
        <Select value={modelType} onChange={handleModelChange}>
          <MenuItem value="xgb">XGBoost</MenuItem>
          <MenuItem value="rf">Random Forest</MenuItem>
        </Select>
      </FormControl>

      <Grid container spacing={2}>
        {Object.keys(form).map((key) => (
          <Grid item xs={6} sm={4} key={key}>
            <TextField
              fullWidth
              label={key}
              name={key}
              value={form[key]}
              onChange={handleChange}
              variant="outlined"
            />
          </Grid>
        ))}
      </Grid>

      <Button
        variant="contained"
        color="primary"
        onClick={handlePredict}
        style={{ marginTop: '20px' }}
      >
        Predict Price
      </Button>

      {result && (
        <Alert severity="success" style={{ marginTop: '20px' }}>
          Predicted Price (TND): {result}
        </Alert>
      )}

      {history.length > 0 && (
        <TableContainer component={Paper} style={{ marginTop: '30px' }}>
          <Typography variant="h6" style={{ padding: '10px' }}>Prediction History</Typography>
          <Table>
            <TableHead>
              <TableRow>
                <TableCell>Model</TableCell>
                <TableCell>Predicted Price</TableCell>
                <TableCell>Area</TableCell>
                <TableCell>Pieces</TableCell>
                <TableCell>Rooms</TableCell>
                <TableCell>Bathroom</TableCell>
                <TableCell>Age</TableCell>
                <TableCell>Luxury Score</TableCell>
                <TableCell>City</TableCell>
                <TableCell>State</TableCell>
              </TableRow>
            </TableHead>
            <TableBody>
              {history.map((entry, index) => (
                <TableRow key={index}>
                  <TableCell>{entry.model}</TableCell>
                  <TableCell>{entry.price}</TableCell>
                  <TableCell>{entry.Area}</TableCell>
                  <TableCell>{entry.pieces}</TableCell>
                  <TableCell>{entry.room}</TableCell>
                  <TableCell>{entry.bathroom}</TableCell>
                  <TableCell>{entry.age}</TableCell>
                  <TableCell>{entry.luxury_score}</TableCell>
                  <TableCell>{entry.city}</TableCell>
                  <TableCell>{entry.state}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </TableContainer>
      )}
    </Container>
  );
}

export default App;
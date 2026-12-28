import React from 'react';
import './App.css';
import AppRoutes from './routes/AppRoutes';

function App() {
  return (
    <div>
      <h1 className="bg-green-600 text-white text-center p-3">
        Auth Frontend
      </h1>

      <AppRoutes />
    </div>
  );
}

export default App;
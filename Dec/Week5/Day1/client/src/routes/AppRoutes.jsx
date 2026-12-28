import React from 'react';
import { Routes, Route } from 'react-router-dom';

import Home from '../pages/public/Home';
import About from '../pages/public/About';

import Login from '../pages/auth/Login';
import Register from '../pages/auth/Register';

import Dashboard from '../pages/admin/Dashboard';
import Users from '../pages/admin/Users';

// Layouts
import PublicLayout from '../layouts/PublicLayout';
import AdminLayout from '../layouts/AdminLayout';

// Protected Routes
import PrivateRoutes from './PrivateRoutes';
import AuthRoutes from './AuthRoutes';

function AppRoutes() {
  return (
    <Routes>

      {/* Public Routes */}
      <Route element={<PublicLayout />}>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
      </Route>

      {/* Auth Routes */}
      <Route element={<AuthRoutes />}>
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
      </Route>

      {/* Admin Routes */}
      <Route element={<PrivateRoutes />}>
        <Route element={<AdminLayout />}>
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/users" element={<Users />} />
        </Route>
      </Route>

    </Routes>
  );
}

export default AppRoutes;

import {
  BrowserRouter,
  Routes,
  Route,
  useNavigate,
  Navigate,
} from "react-router-dom";

import Login from "./components/Login";
import Register from "./components/Register";
import Profile from "./components/Profile";
import EditProfile from "./components/EditProfile";


function ProtectedRoute({ children }) {
  const token = localStorage.getItem("token");

  return token ? children : <Navigate to="/login" replace />;
}


function AppRoutes() {
  const navigate = useNavigate();

  return (
    <Routes>

      {/* LOGIN PAGE */}
      <Route
        path="/"
        element={
          <Login onSwitch={() => navigate("/register")} />
        }
      />

      <Route
        path="/login"
        element={
          <Login onSwitch={() => navigate("/register")} />
        }
      />


      {/* REGISTER PAGE */}
      <Route
        path="/register"
        element={
          <Register onSwitch={() => navigate("/login")} />
        }
      />


      {/* PROFILE PAGE */}
      <Route
        path="/profile"
        element={
          <ProtectedRoute>
            <Profile />
          </ProtectedRoute>
        }
      />


      {/* EDIT PROFILE PAGE */}
      <Route
        path="/edit-profile"
        element={
          <ProtectedRoute>
            <EditProfile />
          </ProtectedRoute>
        }
      />


      {/* INVALID ROUTE */}
      <Route
        path="*"
        element={<Navigate to="/login" replace />}
      />

    </Routes>
  );
}


export default function App() {
  return (
    <BrowserRouter>
      <AppRoutes />
    </BrowserRouter>
  );
}

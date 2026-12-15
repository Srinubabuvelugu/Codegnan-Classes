import { Navigate, Route, Routes } from "react-router-dom";
import Navbar from "./components/Navbar";
import ProtectedRoute from "./components/ProtectedRoute";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Products from "./pages/Products";
import Dashboard from "./pages/admin/Dashboard";

export default function App() {
  return (
    <>
      <Navbar />
      <Routes>
        <Route path="/" element={<Navigate to="/products" replace />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/products" element={<Products />} />

        <Route path="/admin/dashboard" element={
          <ProtectedRoute role="admin"><Dashboard /></ProtectedRoute>
        } />

        <Route path="*" element={<p className="p-10 text-muted">Page not found.</p>} />
      </Routes>
    </>
  );
}

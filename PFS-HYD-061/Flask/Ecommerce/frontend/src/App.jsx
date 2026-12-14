
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";

import Login from "./pages/Login";
import ProtectedRoute from "./components/ProtectedRoute";

// Admin pages
import AdminDashboard from "./pages/admin/AdminDashboard";
import AdminProducts from "./pages/admin/AdminProducts";
import AdminUsers from "./pages/admin/AdminUsers";
import AdminOrders from "./pages/admin/AdminOrders";

// User pages
import UserHome from "./pages/user/UserHome";

function App() {

    return (
        <BrowserRouter>

            <Routes>

                {/* Common login */}
                <Route path="/login" element={<Login />} />

                {/* Admin routes */}
                <Route element={<ProtectedRoute allowedRole="admin" />}>

                    <Route
                        path="/admin/dashboard"
                        element={<AdminDashboard />}
                    />

                    <Route
                        path="/admin/products"
                        element={<AdminProducts />}
                    />

                    <Route
                        path="/admin/users"
                        element={<AdminUsers />}
                    />

                    <Route
                        path="/admin/orders"
                        element={<AdminOrders />}
                    />

                </Route>

                {/* User routes */}
                <Route element={<ProtectedRoute allowedRole="user" />}>

                    <Route
                        path="/user/home"
                        element={<UserHome />}
                    />

                </Route>

                {/* Default route */}
                <Route
                    path="/"
                    element={<Navigate to="/login" replace />}
                />

                <Route
                    path="*"
                    element={<Navigate to="/login" replace />}
                />

            </Routes>

        </BrowserRouter>
    );
}

export default App;

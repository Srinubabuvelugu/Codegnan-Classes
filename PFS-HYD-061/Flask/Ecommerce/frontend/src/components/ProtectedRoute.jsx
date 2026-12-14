
import { useEffect, useState } from "react";
import { Navigate, Outlet } from "react-router-dom";
import API from "../services/api";

function ProtectedRoute({ allowedRole }) {

    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const checkSession = async () => {
            try {
                const response = await API.get("/auth/me");
                setUser(response.data);
            } catch (error) {
                setUser(null);
            } finally {
                setLoading(false);
            }
        };

        checkSession();
    }, []);

    if (loading) {
        return <h3>Checking authentication...</h3>;
    }

    if (!user) {
        return <Navigate to="/login" replace />;
    }

    if (user.role !== allowedRole) {
        return (
            <Navigate
                to={user.role === "admin"
                    ? "/admin/dashboard"
                    : "/user/home"}
                replace
            />
        );
    }

    return <Outlet />;
}

export default ProtectedRoute;

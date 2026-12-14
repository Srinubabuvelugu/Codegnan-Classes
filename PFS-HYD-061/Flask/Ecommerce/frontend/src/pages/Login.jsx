
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../services/api";

function Login() {

    const navigate = useNavigate();

    const [formData, setFormData] = useState({
        email: "",
        password: ""
    });

    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(false);

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
    e.preventDefault();

    setMessage("");
    setLoading(true);

    try {
        console.log("Calling Login API...");

        const response = await API.post("/login", formData);

        console.log("Login Response:", response.data);

        const role = response.data.role;

        if (role === "admin") {
            navigate("/admin/dashboard");
        } 
        else if (role === "user") {
            navigate("/user/home");
        } 
        else {
            setMessage("Invalid user role");
        }

    } catch (error) {

        console.log("Login Error:", error);
        console.log("Server Response:", error.response?.data);

        setMessage(
            error.response?.data?.msg ||
            "Unable to login. Please try again."
        );

    } finally {
        setLoading(false);
    }
};

    return (
        <div className="login-container">
            <form onSubmit={handleSubmit} className="login-form">

                <h2>E-Commerce Login</h2>

                {message && <p>{message}</p>}

                <input
                    type="email"
                    name="email"
                    placeholder="Enter email"
                    value={formData.email}
                    onChange={handleChange}
                    required
                />

                <input
                    type="password"
                    name="password"
                    placeholder="Enter password"
                    value={formData.password}
                    onChange={handleChange}
                    required
                />

                <button type="submit" disabled={loading}>
                    {loading ? "Logging in..." : "Login"}
                </button>

            </form>
        </div>
    );
}

export default Login;

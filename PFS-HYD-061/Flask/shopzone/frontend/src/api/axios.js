import axios from "axios";

export const API_URL = import.meta.env.VITE_API_URL || "http://localhost:5000";

// withCredentials lets the Flask session cookie travel with every request
const api = axios.create({ baseURL: API_URL, withCredentials: true });

// Pull a readable message out of any failed request
export const errMsg = (err) =>
  err.response?.data?.msg || "Cannot reach the server. Is the backend running?";

export const productImage = (filename) =>
  filename ? `${API_URL}/images/products/${filename}` : null;

export const rupees = (value) =>
  new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 })
    .format(Number(value));

export default api;

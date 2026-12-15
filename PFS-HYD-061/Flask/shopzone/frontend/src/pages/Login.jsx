import { useState } from "react";
import { Link, Navigate, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { errMsg } from "../api/axios";
import AuthShell, { Field, ErrorText, PrimaryButton } from "../components/AuthShell";

export default function Login() {
  const { user, login } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [form, setForm] = useState({ email: "", password: "" });
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  // Already logged in? Skip the form.
  if (user) return <Navigate to={user.role === "admin" ? "/admin/dashboard" : "/products"} replace />;

  const onChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const onSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      const u = await login(form.email, form.password);
      const fallback = u.role === "admin" ? "/admin/dashboard" : "/products";
      navigate(location.state?.from?.pathname || fallback, { replace: true });
    } catch (err) {
      setError(errMsg(err));
    } finally {
      setBusy(false);
    }
  };

  return (
    <AuthShell title="Welcome back" subtitle="Log in to continue.">
      <form onSubmit={onSubmit}>
        <Field label="Email" type="email" name="email" value={form.email}
               onChange={onChange} autoComplete="email" required />
        <Field label="Password" type="password" name="password" value={form.password}
               onChange={onChange} autoComplete="current-password" required />
        <ErrorText>{error}</ErrorText>
        <PrimaryButton disabled={busy}>{busy ? "Logging in…" : "Log in"}</PrimaryButton>
      </form>
      <p className="mt-6 text-sm text-muted">
        New here? <Link to="/register" className="font-medium text-brand">Create an account</Link>
      </p>
    </AuthShell>
  );
}

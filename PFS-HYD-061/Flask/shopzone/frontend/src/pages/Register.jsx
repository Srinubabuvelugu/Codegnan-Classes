import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import api, { errMsg } from "../api/axios";
import AuthShell, { Field, ErrorText, PrimaryButton } from "../components/AuthShell";

export default function Register() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    username: "", email: "", phone: "", password: "", confirm_password: "",
  });
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  const onChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const onSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      await api.post("/register", form);
      navigate("/login", { replace: true });
    } catch (err) {
      setError(errMsg(err));
    } finally {
      setBusy(false);
    }
  };

  return (
    <AuthShell title="Create your account" subtitle="It takes under a minute.">
      <form onSubmit={onSubmit}>
        <Field label="Full name" name="username" value={form.username} onChange={onChange} required />
        <Field label="Email" type="email" name="email" value={form.email} onChange={onChange} required />
        <Field label="Phone" type="tel" name="phone" value={form.phone} onChange={onChange} required />
        <Field label="Password (8+ characters)" type="password" name="password"
               value={form.password} onChange={onChange} minLength={8} required />
        <Field label="Confirm password" type="password" name="confirm_password"
               value={form.confirm_password} onChange={onChange} required />
        <ErrorText>{error}</ErrorText>
        <PrimaryButton disabled={busy}>{busy ? "Creating…" : "Create account"}</PrimaryButton>
      </form>
      <p className="mt-6 text-sm text-muted">
        Already registered? <Link to="/login" className="font-medium text-brand">Log in</Link>
      </p>
    </AuthShell>
  );
}

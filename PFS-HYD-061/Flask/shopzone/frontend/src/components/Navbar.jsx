import { Link, NavLink, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

const linkClass = ({ isActive }) =>
  `px-1 py-1 text-sm font-medium border-b-2 ${
    isActive ? "border-brand text-ink" : "border-transparent text-muted hover:text-ink"
  }`;

export default function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = async () => {
    await logout();
    navigate("/login");
  };

  return (
    <header className="bg-white border-b border-line">
      <nav className="mx-auto max-w-6xl px-4 h-16 flex items-center gap-6">
        <Link to="/" className="font-display font-extrabold text-xl tracking-tight">
          Shop<span className="text-brand">Zone</span>
        </Link>

        <NavLink to="/products" className={linkClass}>Products</NavLink>
        {user?.role === "user" && <NavLink to="/cart" className={linkClass}>Cart</NavLink>}
        {user?.role === "admin" && (
          <NavLink to="/admin/dashboard" className={linkClass}>Admin</NavLink>
        )}

        <div className="ml-auto flex items-center gap-4 text-sm">
          {user ? (
            <>
              <span className="text-muted">Hi, {user.username}</span>
              <button onClick={handleLogout} className="font-medium hover:text-brand">
                Log out
              </button>
            </>
          ) : (
            <>
              <Link to="/login" className="font-medium hover:text-brand">Log in</Link>
              <Link to="/register"
                className="rounded-lg bg-brand px-4 py-2 font-medium text-white hover:bg-brand-dark">
                Create account
              </Link>
            </>
          )}
        </div>
      </nav>
    </header>
  );
}

// Shared two-panel layout for Login and Register
export default function AuthShell({ title, subtitle, children }) {
  return (
    <div className="grid min-h-[calc(100vh-4rem)] md:grid-cols-2">
      <div className="hidden md:flex flex-col justify-end bg-brand p-12 text-white">
        <p className="font-display text-6xl font-extrabold leading-[0.95] tracking-tight">
          Everything<br />you need,<br />in one zone.
        </p>
        <p className="mt-6 max-w-sm text-white/80">
          Browse the catalogue, fill your cart and check out in a few taps.
        </p>
      </div>
      <div className="flex items-center justify-center p-6">
        <div className="w-full max-w-sm">
          <h1 className="font-display text-3xl font-bold tracking-tight">{title}</h1>
          <p className="mt-1 mb-8 text-muted">{subtitle}</p>
          {children}
        </div>
      </div>
    </div>
  );
}

export function Field({ label, ...props }) {
  return (
    <label className="block mb-4">
      <span className="mb-1 block text-sm font-medium">{label}</span>
      <input
        {...props}
        className="w-full rounded-lg border border-line bg-white px-3 py-2.5 focus:border-brand focus:outline-none"
      />
    </label>
  );
}

export const ErrorText = ({ children }) =>
  children ? <p role="alert" className="mb-4 text-sm text-danger">{children}</p> : null;

export const PrimaryButton = ({ children, ...props }) => (
  <button
    {...props}
    className="w-full rounded-lg bg-brand py-2.5 font-medium text-white hover:bg-brand-dark disabled:opacity-60"
  >
    {children}
  </button>
);

import { Link, NavLink } from "react-router-dom";

export function AppHeader() {
  return (
    <header className="site-header">
      <div className="site-header-inner">
        <Link to="/" className="brand">
          CaseDraft
        </Link>
        <p className="tagline">
          LLM draft, human gate. Not legal advice. Demo data only.
        </p>
        <NavLink to="/" className="nav-link">
          Cases
        </NavLink>
        <NavLink to="/practice" className="nav-link">
          Practice
        </NavLink>
      </div>
    </header>
  );
}

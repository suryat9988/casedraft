import { useState } from "react";
import { Link } from "react-router-dom";

/**
 * SCENARIO 1 — intentional bugs. Read the brief at /practice/1 then fix this file.
 */
const VENDORS = [
  "Acme Supplies",
  "Northwind Traders",
  "Contoso Cloud",
  "Fabrikam Freight",
  "Adventure Works",
  "Tailspin Toys",
  "Wide World Importers",
  "Litware Inc",
];

export function Scenario1Select() {
  const [vendor, setVendor] = useState("");
  const [open, setOpen] = useState(false);

  return (
    <main>
      <p className="crumb">
        <Link to="/practice">Practice</Link>
        <span aria-hidden="true"> / </span>
        <span>Scenario 1</span>
      </p>
      <h1>Expense vendor</h1>
      <p className="lede">
        Expected: opening the dropdown shows all vendors; the menu is not clipped;
        choosing a vendor closes the menu and shows the selection. Scroll the page
        with the menu open — the menu should stay usable (not stuck in a weird place).
      </p>

      {/* BUG ZONE — fix inside this card without deleting the whole page */}
      <section className="practice-card practice-clip">
        <h2>New expense</h2>
        <p>Amount: $128.40 · Category: Software</p>

        <div className="practice-field">
          <span className="practice-label">Vendor</span>
          <button
            type="button"
            className="practice-select-btn"
            onClick={() => setOpen(!open)}
          >
            {vendor || "Select a vendor…"}
          </button>

          {open ? (
            <ul className="practice-menu">
              {VENDORS.map((name) => (
                <li key={name}>
                  <button
                    type="button"
                    className="practice-menu-item"
                    onClick={() => {
                      setVendor(name);
                      // BUG: menu stays open after selection (fix this too)
                       setOpen(false);
                    }}
                  >
                    {name}
                  </button>
                </li>
              ))}
            </ul>
          ) : null}
        </div>

        <p className="hint">
          Selected: <strong>{vendor || "(none)"}</strong>
        </p>
      </section>

      <div className="practice-spacer" aria-hidden="true">
        <p>Scroll padding so you can test page scroll with the menu open.</p>
        <p>…</p>
        <p>…</p>
        <p>…</p>
      </div>
    </main>
  );
}

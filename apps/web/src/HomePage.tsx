import { useState, type FormEvent, type ReactNode } from "react";
import { Link, useNavigate } from "react-router-dom";
import { fixtures, incidentTypes } from "./fixtures";
import { emptyFacts, useCases } from "./store";
import type { CaseFacts } from "./types";

function Field({
  id,
  label,
  children,
}: {
  id: string;
  label: string;
  children: ReactNode;
}) {
  return (
    <div className="field">
      <label htmlFor={id}>{label}</label>
      {children}
    </div>
  );
}

export function HomePage() {
  const { cases, total, hasMore, loadingMore, create, loadMore } = useCases();
  const navigate = useNavigate();
  const [facts, setFacts] = useState<CaseFacts>(emptyFacts);
  const [error, setError] = useState("");

  function fill(id: string) {
    const fx = fixtures.find((f) => f.id === id);
    if (fx) setFacts({ ...fx.facts });
  }

  async function onSubmit(e: FormEvent) {
    e.preventDefault();
    if (
      !facts.incidentDate ||
      !facts.venue ||
      !facts.incidentType ||
      !facts.injuries ||
      !facts.faultStory
    ) {
      setError("Fill every field. Structured intake is the product — not a blank prompt.");
      return;
    }
    setError("");
    try {
      const created = await create(facts);
      navigate(`/cases/${created.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not create case");
    }
  }

  return (
    <main>
      <h1>Cases</h1>
      <p className="lede">
        Enter facts, generate a draft, edit it, then accept or reject. The model
        must not invent bills or dates — those stay on the form.
      </p>

      <section aria-labelledby="list-heading">
        <h2 id="list-heading">Open a case</h2>
        {cases.length === 0 ? (
          <p>No cases yet.</p>
        ) : (
          <>
          <p className="hint">{total} case{total === 1 ? "" : "s"} total</p>
          <table className="case-table">
            <thead>
              <tr>
                <th scope="col">Title</th>
                <th scope="col">Status</th>
                <th scope="col">Bills (intake)</th>
              </tr>
            </thead>
            <tbody>
              {cases.map((c) => (
                <tr key={c.id}>
                  <td>
                    <Link to={`/cases/${c.id}`}>{c.title}</Link>
                  </td>
                  <td>
                    <span className={`status status-${c.status}`}>{c.status}</span>
                  </td>
                  <td>
                    {c.facts.medicalBillsUsd.toLocaleString("en-US", {
                      style: "currency",
                      currency: "USD",
                      maximumFractionDigits: 0,
                    })}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {hasMore ? (
            <button
              type="button"
              className="load-more"
              onClick={() => void loadMore()}
              disabled={loadingMore}
            >
              {loadingMore ? "Loading…" : "Load more cases"}
            </button>
          ) : null}
          </>
        )}
      </section>

      <section aria-labelledby="new-heading">
        <h2 id="new-heading">New case</h2>
        <p>
          Prefill a fixture if you want to skip typing:{" "}
          <button type="button" className="linkish" onClick={() => fill("rear-end")}>
            rear-end
          </button>
          {" · "}
          <button type="button" className="linkish" onClick={() => fill("slip-fall")}>
            slip and fall
          </button>
        </p>

        <form onSubmit={onSubmit} noValidate>
          {error ? (
            <p className="form-error" role="alert">
              {error}
            </p>
          ) : null}

          <Field id="incidentDate" label="Incident date">
            <input
              id="incidentDate"
              type="date"
              value={facts.incidentDate}
              onChange={(e) =>
                setFacts({ ...facts, incidentDate: e.target.value })
              }
              required
            />
          </Field>
          <Field id="venue" label="Venue">
            <input
              id="venue"
              value={facts.venue}
              onChange={(e) => setFacts({ ...facts, venue: e.target.value })}
              required
              autoComplete="address-level2"
            />
          </Field>
          <Field id="incidentType" label="Incident type">
            <select
              id="incidentType"
              value={facts.incidentType}
              onChange={(e) =>
                setFacts({ ...facts, incidentType: e.target.value })
              }
              required
            >
              <option value="">Select…</option>
              {incidentTypes.map((t) => (
                <option key={t} value={t}>
                  {t}
                </option>
              ))}
            </select>
          </Field>
          <Field id="injuries" label="Injuries">
            <input
              id="injuries"
              value={facts.injuries}
              onChange={(e) => setFacts({ ...facts, injuries: e.target.value })}
              required
            />
          </Field>
          <Field id="bills" label="Medical bills (USD)">
            <input
              id="bills"
              type="number"
              min={0}
              step={1}
              value={facts.medicalBillsUsd || ""}
              onChange={(e) =>
                setFacts({
                  ...facts,
                  medicalBillsUsd: Number(e.target.value) || 0,
                })
              }
              required
            />
          </Field>
          <Field id="fault" label="Fault / what happened">
            <textarea
              id="fault"
              rows={4}
              value={facts.faultStory}
              onChange={(e) =>
                setFacts({ ...facts, faultStory: e.target.value })
              }
              required
            />
          </Field>
          <button type="submit">Create case</button>
        </form>
      </section>
    </main>
  );
}

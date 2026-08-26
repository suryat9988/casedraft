import { useEffect, useId, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useCases } from "./store";

export function CasePage() {
  const { id } = useParams();
  const { get, generate, saveDraft, accept, reject } = useCases();
  const record = id ? get(id) : undefined;
  const [busy, setBusy] = useState(false);
  const [rejectOpen, setRejectOpen] = useState(false);
  const [reason, setReason] = useState("");
  const [rejectError, setRejectError] = useState("");
  const [actionError, setActionError] = useState("");
  const reasonId = useId();
  const locked = record?.status === "accepted";

  useEffect(() => {
    setRejectOpen(false);
    setReason("");
    setRejectError("");
    setActionError("");
  }, [id]);

  if (!record) {
    return (
      <main>
        <h1>Case not found</h1>
        <p>
          Reload while the API is down, or the id is unknown. <Link to="/">Back to cases</Link>
        </p>
      </main>
    );
  }

  const rec = record;

  async function onGenerate() {
    setBusy(true);
    setActionError("");
    try {
      await generate(rec.id);
    } catch (err) {
      setActionError(err instanceof Error ? err.message : "Generate failed");
    } finally {
      setBusy(false);
    }
  }

  async function onAccept() {
    if (!rec.userDraft.trim()) return;
    setActionError("");
    try {
      await accept(rec.id);
    } catch (err) {
      setActionError(err instanceof Error ? err.message : "Accept failed");
    }
  }

  async function onRejectSubmit() {
    if (!reason.trim()) {
      setRejectError("A reject reason is required. That label is how we learn what the model got wrong.");
      return;
    }
    try {
      await reject(rec.id, reason.trim());
      setRejectOpen(false);
      setRejectError("");
    } catch (err) {
      setRejectError(err instanceof Error ? err.message : "Reject failed");
    }
  }

  const bills = record.facts.medicalBillsUsd.toLocaleString("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: 0,
  });

  return (
    <main>
      <p className="crumb">
        <Link to="/">Cases</Link>
        <span aria-hidden="true"> / </span>
        <span>{record.title}</span>
      </p>
      <div className="case-title-row">
        <h1>{record.title}</h1>
        <span className={`status status-${record.status}`}>{record.status}</span>
      </div>

      <div className="split">
        <section className="pane" aria-labelledby="facts-heading">
          <h2 id="facts-heading">Intake (source of truth)</h2>
          <dl className="facts">
            <div>
              <dt>Date</dt>
              <dd>{record.facts.incidentDate}</dd>
            </div>
            <div>
              <dt>Venue</dt>
              <dd>{record.facts.venue}</dd>
            </div>
            <div>
              <dt>Type</dt>
              <dd>{record.facts.incidentType}</dd>
            </div>
            <div>
              <dt>Injuries</dt>
              <dd>{record.facts.injuries}</dd>
            </div>
            <div>
              <dt>Medical bills</dt>
              <dd>{bills}</dd>
            </div>
            <div className="span-2">
              <dt>Fault story</dt>
              <dd>{record.facts.faultStory}</dd>
            </div>
          </dl>
        </section>

        <section className="pane" aria-labelledby="draft-heading">
          <h2 id="draft-heading">Draft</h2>
          <p>
            Edit before you accept. If you never change a word, you are rubber-stamping.
          </p>
          <textarea
            aria-label="Editable draft"
            rows={18}
            value={record.userDraft}
            onChange={(e) => saveDraft(record.id, e.target.value)}
            disabled={locked || busy}
            placeholder="Generate a draft to start. Numbers in the draft should match intake."
          />
          {actionError ? (
            <p className="form-error" role="alert">
              {actionError}
            </p>
          ) : null}
          {record.modelDraft && record.userDraft !== record.modelDraft ? (
            <p className="hint">You have edited the model output. Good — that is the product.</p>
          ) : null}
          {record.status === "rejected" && record.rejectReason ? (
            <p className="hint" role="status">
              Last reject reason: {record.rejectReason}
            </p>
          ) : null}
        </section>
      </div>

      <div className="actions" role="group" aria-label="Draft actions">
        <button type="button" onClick={onGenerate} disabled={busy || locked}>
          {busy ? "Generating…" : record.modelDraft ? "Regenerate" : "Generate draft"}
        </button>
        <button
          type="button"
          className="primary"
          onClick={onAccept}
          disabled={busy || locked || !record.userDraft.trim()}
        >
          Accept
        </button>
        <button
          type="button"
          className="danger"
          onClick={() => setRejectOpen(true)}
          disabled={busy || locked || !record.userDraft.trim()}
        >
          Reject
        </button>
        {busy ? (
          <span className="sr-only" role="status" aria-live="polite">
            Generating draft
          </span>
        ) : null}
      </div>

      {rejectOpen ? (
        <div className="reject-box">
          <label htmlFor={reasonId}>Why are you rejecting this draft?</label>
          <textarea
            id={reasonId}
            rows={3}
            value={reason}
            onChange={(e) => setReason(e.target.value)}
          />
          {rejectError ? (
            <p className="form-error" role="alert">
              {rejectError}
            </p>
          ) : null}
          <div className="actions">
            <button type="button" className="danger" onClick={onRejectSubmit}>
              Confirm reject
            </button>
            <button type="button" onClick={() => setRejectOpen(false)}>
              Cancel
            </button>
          </div>
        </div>
      ) : null}
    </main>
  );
}

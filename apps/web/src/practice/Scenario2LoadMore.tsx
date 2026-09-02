import { useCallback, useEffect, useState } from "react";
import { Link } from "react-router-dom";

/**
 * SCENARIO 2 — intentional bugs. Fix this file (and CSS only if needed).
 * Fake API logs to the console (like Ramp's challenge) — open DevTools.
 */

type Tx = { id: string; merchant: string; amount: number };

const ALL: Tx[] = Array.from({ length: 23 }, (_, i) => ({
  id: `tx-${i + 1}`,
  merchant: `Merchant ${i + 1}`,
  amount: Math.round((20 + i * 3.7) * 100) / 100,
}));

const PAGE_SIZE = 5;

/** Simulated API — do not change the delay/log behavior; fix the React usage. */
function fetchTransactions(page: number): Promise<Tx[]> {
  const start = page * PAGE_SIZE;
  const slice = ALL.slice(start, start + PAGE_SIZE);
  console.log(`[fake-api] GET /transactions?page=${page} → ${slice.length} rows`);
  return new Promise((resolve) => {
    window.setTimeout(() => resolve(slice), 600);
  });
}

export function Scenario2LoadMore() {
  const [items, setItems] = useState<Tx[]>([]);
  const [page, setPage] = useState(0);
  const [loading, setLoading] = useState(false);
  const [done, setDone] = useState(false);

  const load = useCallback(async (pageToLoad: number) => {
    setLoading(true);
    const rows = await fetchTransactions(pageToLoad);
    setItems((prev) => [...prev, ...rows]);
    if (rows.length < PAGE_SIZE) {
      setDone(true);
    }
    setPage(pageToLoad + 1);
    setLoading(false);
  }, []);

  useEffect(() => {
    // initial load page 0
    void load(0);
  }, [load]);

  function onLoadMore() {
    if (loading || done) return;
    void load(page);
  }

  return (
    <main>
      <p className="crumb">
        <Link to="/practice">Practice</Link>
        <span aria-hidden="true"> / </span>
        <span>Scenario 2</span>
      </p>
      <h1>Transactions</h1>
      <p className="lede">
        Expected: first page loads automatically. <strong>Load more</strong> appends the
        next 5 rows (not replace). Button shows loading while fetching, disables when
        loading, and hides/disables when there is no more data. Check the console for
        fake-api logs — page numbers should go 0, then 1, then 2…
      </p>

      <section className="practice-card" style={{ maxWidth: "32rem" }}>
        <ul className="practice-tx-list">
          {items.map((tx) => (
            <li key={tx.id}>
              <span>{tx.merchant}</span>
              <span>${tx.amount.toFixed(2)}</span>
            </li>
          ))}
        </ul>

        {items.length === 0 && !loading ? (
          <p className="hint">No transactions.</p>
        ) : null}

        {!done ? (
          <button
            type="button"
            className="primary"
            style={{ marginTop: "0.75rem" }}
            onClick={onLoadMore}
            disabled={loading}
          >
            {loading ? "Loading…" : "Load more"}
          </button>
        ) : (
          <p className="hint">End of list ({items.length} transactions).</p>
        )}
      </section>
    </main>
  );
}

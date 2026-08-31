/**
 * PRACTICE AREA — Ramp-style frontend drills.
 * Bugs are intentional. Fix them; don't rewrite from scratch unless needed.
 * No new npm packages.
 */
import { Link } from "react-router-dom";

const drills = [
  {
    id: "1",
    title: "Scenario 1 — Select dropdown",
    blurb: "Overflow clip + close on select.",
  },
  {
    id: "2",
    title: "Scenario 2 — Load more",
    blurb: "Async pagination: append, next page, loading UX.",
  },
];

export function PracticeHome() {
  return (
    <main>
      <h1>Frontend practice</h1>
      <p className="lede">
        Ramp-style drills in this app. I give the expected behavior; you find and
        fix the bug. Start the API if the banner complains — these drills do not
        need it.
      </p>
      <ul className="practice-list">
        {drills.map((d) => (
          <li key={d.id}>
            {d.locked ? (
              <span className="practice-locked">
                {d.title} — {d.blurb}
              </span>
            ) : (
              <Link to={`/practice/${d.id}`}>
                <strong>{d.title}</strong>
                <span> — {d.blurb}</span>
              </Link>
            )}
          </li>
        ))}
      </ul>
    </main>
  );
}

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useRef,
  useState,
  type ReactNode,
} from "react";
import * as api from "./api";
import { emptyFacts, type CaseFacts, type CaseRecord } from "./types";

type CaseStore = {
  cases: CaseRecord[];
  total: number;
  page: number;
  hasMore: boolean;
  loading: boolean;
  loadingMore: boolean;
  error: string;
  draftSaveError: string;
  get: (id: string) => CaseRecord | undefined;
  create: (facts: CaseFacts) => Promise<CaseRecord>;
  generate: (id: string) => Promise<void>;
  saveDraft: (id: string, userDraft: string) => void;
  accept: (id: string) => Promise<void>;
  reject: (id: string, reason: string) => Promise<void>;
  refresh: () => Promise<void>;
  loadMore: () => Promise<void>;
};

const Ctx = createContext<CaseStore | null>(null);
const PAGE_SIZE = 10;

function replace(list: CaseRecord[], record: CaseRecord) {
  const rest = list.filter((c) => c.id !== record.id);
  return [record, ...rest];
}

export function CaseProvider({ children }: { children: ReactNode }) {
  const [cases, setCases] = useState<CaseRecord[]>([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(0);
  const [hasMore, setHasMore] = useState(false);
  const [loading, setLoading] = useState(true);
  const [loadingMore, setLoadingMore] = useState(false);
  const [error, setError] = useState("");
  const [draftSaveError, setDraftSaveError] = useState("");
  const draftTimers = useRef<Record<string, number>>({});

  const refresh = useCallback(async () => {
    const result = await api.listCases(0, PAGE_SIZE);
    setCases(result.items);
    setTotal(result.total);
    setPage(0);
    setHasMore(result.hasMore);
  }, []);

  const loadMore = useCallback(async () => {
    if (loadingMore || !hasMore) return;
    setLoadingMore(true);
    try {
      const nextPage = page + 1;
      const result = await api.listCases(nextPage, PAGE_SIZE);
      setCases((prev) => {
        const ids = new Set(prev.map((c) => c.id));
        const merged = [...prev, ...result.items.filter((c) => !ids.has(c.id))];
        return merged;
      });
      setPage(nextPage);
      setHasMore(result.hasMore);
      setTotal(result.total);
    } finally {
      setLoadingMore(false);
    }
  }, [hasMore, loadingMore, page]);

  useEffect(() => {
    let cancelled = false;
    const timer = window.setTimeout(() => {
      if (!cancelled) {
        setError(
          "API is slow or not running. For Practice drills you can ignore this — open Practice in the nav. To load cases: cd apps/api && python -m uvicorn app.main:app --reload --port 8000",
        );
        setLoading(false);
      }
    }, 4000);

    refresh()
      .then(() => {
        if (!cancelled) setError("");
      })
      .catch((err: Error) => {
        if (!cancelled) {
          setError(
            err.message ||
              "Cannot reach the API. Start it with: cd apps/api && python -m uvicorn app.main:app --reload --port 8000",
          );
        }
      })
      .finally(() => {
        if (!cancelled) {
          window.clearTimeout(timer);
          setLoading(false);
        }
      });

    return () => {
      cancelled = true;
      window.clearTimeout(timer);
    };
  }, [refresh]);

  const get = useCallback(
    (id: string) => cases.find((c) => c.id === id),
    [cases],
  );

  const create = useCallback(async (facts: CaseFacts) => {
    const record = await api.createCase(facts);
    setCases((prev) => [record, ...prev]);
    setTotal((t) => t + 1);
    return record;
  }, []);

  const generate = useCallback(async (id: string) => {
    const record = await api.generateCase(id);
    setCases((prev) => replace(prev, record));
  }, []);

  const saveDraft = useCallback((id: string, userDraft: string) => {
    setCases((prev) =>
      prev.map((c) => (c.id === id ? { ...c, userDraft } : c)),
    );
    setDraftSaveError("");
    window.clearTimeout(draftTimers.current[id]);
    draftTimers.current[id] = window.setTimeout(() => {
      api
        .saveDraft(id, userDraft)
        .then((record) => {
          setCases((prev) => replace(prev, record));
          setDraftSaveError("");
        })
        .catch((err: Error) => {
          setDraftSaveError(err.message || "Failed to save draft");
        });
    }, 400);
  }, []);

  const accept = useCallback(async (id: string) => {
    const record = await api.acceptCase(id);
    setCases((prev) => replace(prev, record));
  }, []);

  const reject = useCallback(async (id: string, reason: string) => {
    const record = await api.rejectCase(id, reason);
    setCases((prev) => replace(prev, record));
  }, []);

  const value = useMemo(
    () => ({
      cases,
      total,
      page,
      hasMore,
      loading,
      loadingMore,
      error,
      draftSaveError,
      get,
      create,
      generate,
      saveDraft,
      accept,
      reject,
      refresh,
      loadMore,
    }),
    [
      cases,
      total,
      page,
      hasMore,
      loading,
      loadingMore,
      error,
      draftSaveError,
      get,
      create,
      generate,
      saveDraft,
      accept,
      reject,
      refresh,
      loadMore,
    ],
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useCases() {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useCases must be inside CaseProvider");
  return ctx;
}

export { emptyFacts };

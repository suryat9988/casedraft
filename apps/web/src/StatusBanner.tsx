import { useCases } from "./store";

export function StatusBanner() {
  const { loading, error } = useCases();
  if (loading) {
    return (
      <p className="banner" role="status">
        Loading cases from the API…
      </p>
    );
  }
  if (error) {
    return (
      <p className="banner banner-error" role="alert">
        {error}
      </p>
    );
  }
  return null;
}

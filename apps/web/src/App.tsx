import { BrowserRouter, Route, Routes } from "react-router-dom";
import { AppHeader } from "./AppHeader";
import { CasePage } from "./CasePage";
import { HomePage } from "./HomePage";
import { StatusBanner } from "./StatusBanner";
import { CaseProvider } from "./store";

export default function App() {
  return (
    <BrowserRouter>
      <CaseProvider>
        <AppHeader />
        <StatusBanner />
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/cases/:id" element={<CasePage />} />
        </Routes>
      </CaseProvider>
    </BrowserRouter>
  );
}

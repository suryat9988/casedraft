import { BrowserRouter, Route, Routes } from "react-router-dom";
import { AppHeader } from "./AppHeader";
import { CasePage } from "./CasePage";
import { HomePage } from "./HomePage";
import { PracticeHome } from "./practice/PracticeHome";
import { Scenario1Select } from "./practice/Scenario1Select";
import { Scenario2LoadMore } from "./practice/Scenario2LoadMore";
import { StatusBanner } from "./StatusBanner";
import { CaseProvider } from "./store";

function CaseRoutes() {
  return (
    <CaseProvider>
      <StatusBanner />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/cases/:id" element={<CasePage />} />
      </Routes>
    </CaseProvider>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <AppHeader />
      <Routes>
        <Route path="/practice" element={<PracticeHome />} />
        <Route path="/practice/1" element={<Scenario1Select />} />
        <Route path="/practice/2" element={<Scenario2LoadMore />} />
        <Route path="/*" element={<CaseRoutes />} />
      </Routes>
    </BrowserRouter>
  );
}

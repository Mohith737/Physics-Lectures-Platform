import { Navigate, Route, Routes } from "react-router-dom";
import { ProtectedRoute } from "./components/ProtectedRoute";
import { LoginPage } from "./pages/LoginPage";
import { CoursesPage } from "./pages/CoursesPage";
import { HomePage } from "./pages/HomePage";
import { VideoPage } from "./pages/VideoPage";
import { ResourcesPage } from "./pages/ResourcesPage";
import { ChatbotDrawer } from "./components/ChatbotDrawer";
import { FEATURES } from "./lib/featureFlags";

function App() {
  return (
    <>
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route element={<ProtectedRoute />}>
          <Route path="/" element={<CoursesPage />} />
          <Route path="/course/:courseId" element={<HomePage />} />
          <Route path="/video/:id" element={<VideoPage />} />
          <Route path="/resources" element={<ResourcesPage />} />
        </Route>
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
      {FEATURES.chatbot && <ChatbotDrawer />}
    </>
  );
}

export default App;

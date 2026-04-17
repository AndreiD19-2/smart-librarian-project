// src/App.jsx
import { BrowserRouter, Routes, Route, Navigate, useLocation } from "react-router-dom";
import { AuthProvider } from "@/auth/AuthContext";
import ProtectedRoute from "@/auth/ProtectedRoute";
import Navbar from "@/components/Navbar";
import Sidebar from "@/components/Sidebar";

import LoginPage from "@/pages/Login";
import RegisterPage from "@/pages/Register";
import ChatPage from "@/pages/Chat";
import PlansPage from "@/pages/Plans";
import AccountPage from "@/pages/Account";
import ForgotPassword from "@/pages/ForgotPassword";
import ResetPassword from "@/pages/ResetPassword";
import AdminPage from "@/pages/AdminPage";

function Shell() {
  const location = useLocation();

  // 🔓 Paginile publice (fără Navbar/Sidebar)
  const isAuthPage =
    ["/login", "/register", "/forgot-password", "/reset-password"].includes(location.pathname);

  // 🔐 Paginile fără Sidebar (ex: admin dashboard)
  const hideSidebar = isAuthPage || location.pathname.startsWith("/admin");

  return (
    <div className="flex">
      {/* Sidebar doar pentru useri autentificați */}
      {!hideSidebar && <Sidebar />}

      <main
        className={
          hideSidebar
            ? "w-full"
            : "flex-1 ml-60 bg-slate-950 text-gray-100 min-h-screen"
        }
      >
        {/* Navbar doar pe paginile interne non-admin */}
        {!isAuthPage && !location.pathname.startsWith("/admin") && <Navbar />}

        <Routes>
          {/* 🔁 Redirect default */}
          <Route path="/" element={<Navigate to="/chat" replace />} />

          {/* 🌍 Public */}
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
          <Route path="/forgot-password" element={<ForgotPassword />} />
          <Route path="/reset-password" element={<ResetPassword />} />

          {/* 👥 User autenticat + plan activ */}
          <Route
            path="/chat"
            element={
              <ProtectedRoute requirePlan>
                <ChatPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/plans"
            element={
              <ProtectedRoute>
                <PlansPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/account"
            element={
              <ProtectedRoute>
                <AccountPage />
              </ProtectedRoute>
            }
          />

          {/* 👑 Doar admini */}
          <Route
            path="/admin"
            element={
              <ProtectedRoute requireAdmin>
                <AdminPage />
              </ProtectedRoute>
            }
          />

          {/* 🧱 Fallback */}
          <Route path="*" element={<div className="p-6">404 — Pagina nu există.</div>} />
        </Routes>
      </main>
    </div>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Shell />
      </BrowserRouter>
    </AuthProvider>
  );
}

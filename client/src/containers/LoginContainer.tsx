import { type FormEvent, useState } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import Box from "@mui/material/Box";
import Card from "@mui/material/Card";
import CardContent from "@mui/material/CardContent";
import Typography from "@mui/material/Typography";
import TextField from "@mui/material/TextField";
import Button from "@mui/material/Button";
import Alert from "@mui/material/Alert";
import CircularProgress from "@mui/material/CircularProgress";
import { useAuth, loginWithPassword } from "../lib/auth";
import { useQueryClient } from "@tanstack/react-query";

export function LoginContainer() {
  const { data: user, isLoading } = useAuth();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [form, setForm] = useState({ username: "", password: "" });
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  if (!isLoading && user) return <Navigate to="/" replace />;

  const update = (field: string) => (e: React.ChangeEvent<HTMLInputElement>) =>
    setForm((f) => ({ ...f, [field]: e.target.value }));

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setError("");
    setSubmitting(true);
    try {
      await loginWithPassword(form.username, form.password);
      queryClient.invalidateQueries({ queryKey: ["auth-user"] });
      navigate("/");
    } catch (err: unknown) {
      const msg = (err as { response?: { data?: { detail?: string } } })?.response?.data?.detail;
      setError(msg ?? "Something went wrong");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <Box
      sx={{
        minHeight: "100vh",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        px: 2,
        bgcolor: "background.default",
      }}
    >
      <Card sx={{ maxWidth: 440, width: "100%", border: 1, borderColor: "divider" }} elevation={0}>
        <CardContent sx={{ p: 4 }}>
          <Box sx={{ display: "flex", alignItems: "center", gap: 1.5, mb: 3 }}>
            <Box
              sx={{
                width: 40,
                height: 40,
                borderRadius: 2,
                background: "linear-gradient(135deg, #3b82f6, #8b5cf6)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontWeight: 800,
                fontSize: 13,
                color: "white",
              }}
            >
              QP
            </Box>
            <Box>
              <Typography variant="subtitle1" fontWeight={700}>
                Quantum Physics Bootcamp
              </Typography>
              <Typography variant="caption" color="text.secondary">
                MIT 8.04 — Interactive Learning
              </Typography>
            </Box>
          </Box>

          <Typography variant="h6" fontWeight={600} sx={{ mb: 3 }}>
            Sign In
          </Typography>

          {isLoading ? (
            <Box sx={{ display: "flex", justifyContent: "center", py: 4 }}>
              <CircularProgress size={24} />
            </Box>
          ) : (
            <Box component="form" onSubmit={submit} sx={{ display: "flex", flexDirection: "column", gap: 2 }}>
              <TextField
                label="Username"
                value={form.username}
                onChange={update("username")}
                required
                size="small"
                fullWidth
              />
              <TextField
                label="Password"
                type="password"
                value={form.password}
                onChange={update("password")}
                required
                size="small"
                fullWidth
              />
              {error && <Alert severity="error">{error}</Alert>}
              <Button type="submit" variant="contained" disabled={submitting} fullWidth>
                {submitting ? "Please wait..." : "Sign In"}
              </Button>
              <Typography variant="caption" color="text.secondary" textAlign="center">
                Demo: <strong>alice_quantum</strong> / <strong>pass1234</strong>
              </Typography>
            </Box>
          )}
        </CardContent>
      </Card>
    </Box>
  );
}

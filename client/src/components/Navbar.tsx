import AppBar from "@mui/material/AppBar";
import Toolbar from "@mui/material/Toolbar";
import Typography from "@mui/material/Typography";
import Button from "@mui/material/Button";
import Box from "@mui/material/Box";
import { Link, useNavigate } from "react-router-dom";
import { useAuth, logout } from "../lib/auth";
import { useQueryClient } from "@tanstack/react-query";

export function Navbar() {
  const { data: user } = useAuth();
  const navigate = useNavigate();
  const queryClient = useQueryClient();

  const handleLogout = () => {
    logout();
    queryClient.clear();
    navigate("/login");
  };

  return (
    <AppBar position="sticky" sx={{ bgcolor: "background.paper", borderBottom: 1, borderColor: "divider" }} elevation={0}>
      <Toolbar>
        <Box
          component={Link}
          to="/"
          sx={{ display: "flex", alignItems: "center", gap: 1, textDecoration: "none", flexGrow: 1 }}
        >
          <Box
            sx={{
              width: 32,
              height: 32,
              borderRadius: 2,
              background: "linear-gradient(135deg, #3b82f6, #8b5cf6)",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              fontWeight: 700,
              fontSize: 12,
              color: "white",
            }}
          >
            QP
          </Box>
          <Typography variant="subtitle1" fontWeight={600} color="text.primary">
            Quantum Physics Bootcamp
          </Typography>
        </Box>

        <Box sx={{ display: "flex", gap: 1, alignItems: "center" }}>
          <Button component={Link} to="/" color="inherit" size="small">Courses</Button>
          <Button component={Link} to="/resources" color="inherit" size="small">Resources</Button>
          {user ? (
            <>
              <Typography variant="body2" color="text.secondary" sx={{ mx: 1 }}>
                {user.username}
              </Typography>
              <Button onClick={handleLogout} color="inherit" size="small">Logout</Button>
            </>
          ) : (
            <Button component={Link} to="/login" variant="contained" size="small">Login</Button>
          )}
        </Box>
      </Toolbar>
    </AppBar>
  );
}

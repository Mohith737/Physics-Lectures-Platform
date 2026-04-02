import Box from "@mui/material/Box";
import Typography from "@mui/material/Typography";
import Card from "@mui/material/Card";
import CardContent from "@mui/material/CardContent";
import Button from "@mui/material/Button";
import Chip from "@mui/material/Chip";
import Grid from "@mui/material/Grid";
import Skeleton from "@mui/material/Skeleton";
import DownloadIcon from "@mui/icons-material/Download";
import PictureAsPdfIcon from "@mui/icons-material/PictureAsPdf";
import { useResources } from "../data/queries/useResources";

const API_URL = import.meta.env.VITE_API_URL ?? "";

export function ResourcesContainer() {
  const { data: resources, isLoading } = useResources();
  const token = localStorage.getItem("token");

  const downloadUrl = (id: number) =>
    `${API_URL}/api/v1/resources/download/${id}?token=${token}`;

  return (
    <Box sx={{ maxWidth: 1100, mx: "auto", px: { xs: 2, sm: 3 }, py: 4 }}>
      <Typography variant="h4" fontWeight={700} gutterBottom>
        Course Resources
      </Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 4 }}>
        Supplementary materials, problem sets, and reference sheets for MIT 8.04.
      </Typography>

      {isLoading ? (
        <Grid container spacing={2}>
          {Array.from({ length: 6 }).map((_, i) => (
            <Grid item xs={12} sm={6} md={4} key={i}>
              <Card sx={{ border: 1, borderColor: "divider" }} elevation={0}>
                <CardContent>
                  <Skeleton width="70%" height={24} />
                  <Skeleton width="100%" />
                  <Skeleton width="40%" />
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      ) : (
        <Grid container spacing={2}>
          {resources?.map((r) => (
            <Grid item xs={12} sm={6} md={4} key={r.id}>
              <Card sx={{ border: 1, borderColor: "divider", height: "100%", display: "flex", flexDirection: "column" }} elevation={0}>
                <CardContent sx={{ flex: 1 }}>
                  <Box sx={{ display: "flex", alignItems: "flex-start", gap: 1.5, mb: 1.5 }}>
                    <PictureAsPdfIcon color="error" />
                    <Box>
                      <Typography variant="subtitle2" fontWeight={600} gutterBottom>
                        {r.title}
                      </Typography>
                      <Chip label={r.file_type.toUpperCase()} size="small" variant="outlined" />
                    </Box>
                  </Box>
                  {r.description && (
                    <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                      {r.description}
                    </Typography>
                  )}
                </CardContent>
                <Box sx={{ p: 2, pt: 0 }}>
                  <Button
                    variant="outlined"
                    size="small"
                    startIcon={<DownloadIcon />}
                    href={downloadUrl(r.id)}
                    target="_blank"
                    fullWidth
                  >
                    Download
                  </Button>
                </Box>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  );
}

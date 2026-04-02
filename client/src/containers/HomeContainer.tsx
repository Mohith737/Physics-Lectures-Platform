import { useParams } from "react-router-dom";
import Box from "@mui/material/Box";
import Typography from "@mui/material/Typography";
import Grid from "@mui/material/Grid";
import LinearProgress from "@mui/material/LinearProgress";
import Skeleton from "@mui/material/Skeleton";
import Card from "@mui/material/Card";
import Button from "@mui/material/Button";
import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import { Link } from "react-router-dom";
import { useVideos } from "../data/queries/useVideos";
import { useCourse } from "../data/queries/useCourses";
import { VideoCard } from "../components/VideoCard";

export function HomeContainer() {
  const { courseId } = useParams<{ courseId: string }>();
  const courseIdNum = Number(courseId);
  const { data: course } = useCourse(courseIdNum);
  const { data: videos, isLoading } = useVideos(courseIdNum);

  const completedCount = videos?.filter((v) => v.completed).length ?? 0;
  const totalVideos = videos?.length ?? 0;
  const overallProgress =
    totalVideos > 0
      ? Math.round(
          (videos!.reduce((sum, v) => sum + Math.min(v.watched_until / (v.duration || 1), 1), 0) /
            totalVideos) *
            100
        )
      : 0;

  return (
    <Box sx={{ maxWidth: 1400, mx: "auto", px: { xs: 2, sm: 3 }, py: 4 }}>
      <Button
        component={Link}
        to="/"
        startIcon={<ArrowBackIcon />}
        size="small"
        sx={{ mb: 2, color: "text.secondary" }}
      >
        Back to courses
      </Button>

      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" fontWeight={700} gutterBottom>
          {course?.title ?? "Course"}
        </Typography>
        {course?.description && (
          <Typography variant="body2" color="text.secondary" gutterBottom>
            {course.description}
          </Typography>
        )}

        {videos && (
          <Card sx={{ mt: 2, p: 2.5, border: 1, borderColor: "divider" }} elevation={0}>
            <Box sx={{ display: "flex", alignItems: "center", gap: 4 }}>
              <Box>
                <Typography variant="h4" fontWeight={700}>
                  {completedCount}/{totalVideos}
                </Typography>
                <Typography variant="caption" color="text.secondary">
                  Completed
                </Typography>
              </Box>
              <Box sx={{ flex: 1 }}>
                <Box sx={{ display: "flex", justifyContent: "space-between", mb: 0.5 }}>
                  <Typography variant="caption" color="text.secondary">
                    Overall progress
                  </Typography>
                  <Typography variant="caption" color="text.secondary">
                    {overallProgress}%
                  </Typography>
                </Box>
                <LinearProgress
                  variant="determinate"
                  value={overallProgress}
                  sx={{ height: 8, borderRadius: 4 }}
                />
              </Box>
            </Box>
          </Card>
        )}
      </Box>

      {isLoading ? (
        <Grid container spacing={2}>
          {Array.from({ length: 12 }).map((_, i) => (
            <Grid item xs={12} sm={6} md={4} lg={3} key={i}>
              <Card sx={{ border: 1, borderColor: "divider" }} elevation={0}>
                <Skeleton variant="rectangular" sx={{ aspectRatio: "16/9" }} />
                <Box sx={{ p: 2 }}>
                  <Skeleton width="80%" />
                  <Skeleton width="50%" />
                </Box>
              </Card>
            </Grid>
          ))}
        </Grid>
      ) : (
        <Grid container spacing={2}>
          {videos?.map((video) => (
            <Grid item xs={12} sm={6} md={4} lg={3} key={video.id}>
              <VideoCard video={video} />
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  );
}

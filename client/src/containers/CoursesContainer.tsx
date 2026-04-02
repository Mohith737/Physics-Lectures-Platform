import Box from "@mui/material/Box";
import Typography from "@mui/material/Typography";
import Grid from "@mui/material/Grid";
import Skeleton from "@mui/material/Skeleton";
import Card from "@mui/material/Card";
import { useCourses } from "../data/queries/useCourses";
import { CourseCard } from "../components/CourseCard";

export function CoursesContainer() {
  const { data: courses, isLoading } = useCourses();

  return (
    <Box sx={{ maxWidth: 1400, mx: "auto", px: { xs: 2, sm: 3 }, py: 4 }}>
      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" fontWeight={700} gutterBottom>
          Available Courses
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Browse courses and enroll to start learning
        </Typography>
      </Box>

      {isLoading ? (
        <Grid container spacing={3}>
          {Array.from({ length: 3 }).map((_, i) => (
            <Grid item xs={12} sm={6} md={4} key={i}>
              <Card sx={{ border: 1, borderColor: "divider" }} elevation={0}>
                <Skeleton variant="rectangular" sx={{ aspectRatio: "16/9" }} />
                <Box sx={{ p: 2 }}>
                  <Skeleton width="80%" />
                  <Skeleton width="60%" />
                </Box>
              </Card>
            </Grid>
          ))}
        </Grid>
      ) : (
        <Grid container spacing={3}>
          {courses?.map((course) => (
            <Grid item xs={12} sm={6} md={4} key={course.id}>
              <CourseCard course={course} />
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  );
}

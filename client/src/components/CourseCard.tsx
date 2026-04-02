import Card from "@mui/material/Card";
import CardContent from "@mui/material/CardContent";
import CardMedia from "@mui/material/CardMedia";
import Typography from "@mui/material/Typography";
import Button from "@mui/material/Button";
import Chip from "@mui/material/Chip";
import Box from "@mui/material/Box";
import { useNavigate } from "react-router-dom";
import type { Course } from "../lib/api";
import { useEnroll } from "../data/mutations/useEnroll";

interface Props {
  course: Course;
}

export function CourseCard({ course }: Props) {
  const navigate = useNavigate();
  const { mutate: enroll, isPending } = useEnroll();

  return (
    <Card
      sx={{
        border: 1,
        borderColor: "divider",
        display: "flex",
        flexDirection: "column",
        height: "100%",
      }}
      elevation={0}
    >
      {course.thumbnail_url && (
        <CardMedia
          component="img"
          image={course.thumbnail_url}
          alt={course.title}
          sx={{ aspectRatio: "16/9", objectFit: "cover" }}
        />
      )}
      <CardContent sx={{ flex: 1, display: "flex", flexDirection: "column", gap: 1.5 }}>
        <Typography variant="h6" fontWeight={600}>
          {course.title}
        </Typography>
        {course.description && (
          <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.7 }}>
            {course.description}
          </Typography>
        )}
        <Box sx={{ display: "flex", gap: 1, mt: "auto", alignItems: "center" }}>
          <Chip
            label={`${course.video_count} lectures`}
            size="small"
            variant="outlined"
          />
          {course.is_enrolled && (
            <Chip label="Enrolled" size="small" color="success" />
          )}
        </Box>
        <Box sx={{ mt: 1 }}>
          {course.is_enrolled ? (
            <Button
              variant="contained"
              fullWidth
              onClick={() => navigate(`/course/${course.id}`)}
            >
              View Course
            </Button>
          ) : (
            <Button
              variant="outlined"
              fullWidth
              disabled={isPending}
              onClick={() => enroll(course.id)}
            >
              {isPending ? "Enrolling..." : "Enroll"}
            </Button>
          )}
        </Box>
      </CardContent>
    </Card>
  );
}

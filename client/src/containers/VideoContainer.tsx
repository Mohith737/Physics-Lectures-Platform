import { useState, useCallback } from "react";
import { useParams, Link } from "react-router-dom";
import Box from "@mui/material/Box";
import Typography from "@mui/material/Typography";
import LinearProgress from "@mui/material/LinearProgress";
import Button from "@mui/material/Button";
import Chip from "@mui/material/Chip";
import Skeleton from "@mui/material/Skeleton";
import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import CheckCircleIcon from "@mui/icons-material/CheckCircle";
import { useVideo } from "../data/queries/useVideos";
import { VideoPlayer } from "../components/VideoPlayer";
import { formatDuration } from "../lib/api";

export function VideoContainer() {
  const { id } = useParams<{ id: string }>();
  const videoId = Number(id);
  const { data: video, isLoading } = useVideo(videoId);
  const [watchedUntil, setWatchedUntil] = useState<number | null>(null);

  const handleTimeUpdate = useCallback((seconds: number) => {
    setWatchedUntil((prev) => (prev === null ? seconds : Math.max(prev, seconds)));
  }, []);

  if (isLoading) {
    return (
      <Box sx={{ maxWidth: 1100, mx: "auto", px: { xs: 2, sm: 3 }, py: 4 }}>
        <Skeleton variant="rectangular" sx={{ aspectRatio: "16/9", borderRadius: 2, mb: 2 }} />
        <Skeleton width="60%" height={32} />
        <Skeleton width="40%" />
      </Box>
    );
  }

  if (!video) return null;

  const currentWatched = watchedUntil ?? video.watched_until;
  const progress = video.duration > 0
    ? Math.min(100, Math.round((currentWatched / video.duration) * 100))
    : 0;

  return (
    <Box sx={{ maxWidth: 1100, mx: "auto", px: { xs: 2, sm: 3 }, py: 4 }}>
      <Button
        component={Link}
        to={`/course/${video.course_id}`}
        startIcon={<ArrowBackIcon />}
        size="small"
        sx={{ mb: 2, color: "text.secondary" }}
      >
        Back to lectures
      </Button>

      <VideoPlayer
        youtubeId={video.youtube_id}
        videoId={video.id}
        startAt={video.watched_until}
        onTimeUpdate={handleTimeUpdate}
      />

      {/* Progress */}
      <Box sx={{ mt: 2, p: 2.5, border: 1, borderColor: "divider", borderRadius: 2 }}>
        <Box sx={{ display: "flex", justifyContent: "space-between", mb: 1 }}>
          <Typography variant="body2" color="text.secondary">
            Your progress
          </Typography>
          <Typography variant="body2" color="text.secondary">
            {formatDuration(currentWatched)} / {formatDuration(video.duration)} · {progress}%
          </Typography>
        </Box>
        <LinearProgress variant="determinate" value={progress} sx={{ height: 6, borderRadius: 3 }} />
        {(video.completed || progress === 100) && (
          <Box sx={{ display: "flex", alignItems: "center", gap: 0.5, mt: 1 }}>
            <CheckCircleIcon color="success" fontSize="small" />
            <Typography variant="caption" color="success.main">
              Lecture completed!
            </Typography>
          </Box>
        )}
      </Box>

      {/* Info */}
      <Box sx={{ mt: 2 }}>
        <Box sx={{ display: "flex", gap: 1, mb: 1, flexWrap: "wrap" }}>
          <Chip label={`Lecture ${video.order_index}`} size="small" variant="outlined" />
          <Chip label={formatDuration(video.duration)} size="small" variant="outlined" />
        </Box>
        <Typography variant="h6" fontWeight={600} gutterBottom>
          {video.title}
        </Typography>
        {video.description && (
          <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.7 }}>
            {video.description}
          </Typography>
        )}
      </Box>
    </Box>
  );
}

import Card from "@mui/material/Card";
import CardActionArea from "@mui/material/CardActionArea";
import CardContent from "@mui/material/CardContent";
import Typography from "@mui/material/Typography";
import Box from "@mui/material/Box";
import LinearProgress from "@mui/material/LinearProgress";
import Chip from "@mui/material/Chip";
import CheckCircleIcon from "@mui/icons-material/CheckCircle";
import PlayArrowIcon from "@mui/icons-material/PlayArrow";
import { useNavigate } from "react-router-dom";
import { type Video, formatDuration } from "../lib/api";

interface Props {
  video: Video;
}

export function VideoCard({ video }: Props) {
  const navigate = useNavigate();
  const progress = video.duration > 0
    ? Math.min(100, Math.round((video.watched_until / video.duration) * 100))
    : 0;

  return (
    <Card
      sx={{ bgcolor: "background.paper", border: 1, borderColor: "divider", borderRadius: 2 }}
      elevation={0}
    >
      <CardActionArea onClick={() => navigate(`/video/${video.id}`)}>
        {/* Thumbnail */}
        <Box sx={{ position: "relative", aspectRatio: "16/9", overflow: "hidden", bgcolor: "grey.900" }}>
          <Box
            component="img"
            src={`https://img.youtube.com/vi/${video.youtube_id}/maxresdefault.jpg`}
            alt={video.title}
            sx={{ width: "100%", height: "100%", objectFit: "cover" }}
            onError={(e: React.SyntheticEvent<HTMLImageElement>) => {
              e.currentTarget.src = `https://img.youtube.com/vi/${video.youtube_id}/hqdefault.jpg`;
            }}
          />
          <Box
            sx={{
              position: "absolute",
              inset: 0,
              bgcolor: "rgba(0,0,0,0.3)",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
            }}
          >
            <Box
              sx={{
                width: 44,
                height: 44,
                borderRadius: "50%",
                bgcolor: "rgba(255,255,255,0.2)",
                backdropFilter: "blur(4px)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              <PlayArrowIcon sx={{ color: "white" }} />
            </Box>
          </Box>

          {video.completed && (
            <Chip
              icon={<CheckCircleIcon />}
              label="Done"
              size="small"
              color="success"
              sx={{ position: "absolute", top: 8, right: 8 }}
            />
          )}

          <Typography
            variant="caption"
            sx={{
              position: "absolute",
              bottom: 8,
              right: 8,
              bgcolor: "rgba(0,0,0,0.75)",
              color: "white",
              px: 0.75,
              py: 0.25,
              borderRadius: 0.5,
            }}
          >
            {formatDuration(video.duration)}
          </Typography>

          {progress > 0 && (
            <LinearProgress
              variant="determinate"
              value={progress}
              sx={{ position: "absolute", bottom: 0, left: 0, right: 0, height: 3 }}
            />
          )}
        </Box>

        <CardContent sx={{ p: 2 }}>
          <Box sx={{ display: "flex", gap: 1.5, alignItems: "flex-start" }}>
            <Typography variant="h5" fontWeight={700} color="text.disabled" sx={{ lineHeight: 1.2, mt: 0.3 }}>
              {String(video.order_index).padStart(2, "0")}
            </Typography>
            <Box>
              <Typography variant="body2" fontWeight={600} sx={{ lineHeight: 1.3 }}>
                {video.title}
              </Typography>
              <Typography variant="caption" color="text.secondary" sx={{ mt: 0.5, display: "block" }}>
                {progress > 0 ? `${progress}% watched` : "Not started"}
              </Typography>
            </Box>
          </Box>
        </CardContent>
      </CardActionArea>
    </Card>
  );
}

import { useEffect, useRef, useCallback } from "react";
import Box from "@mui/material/Box";
import { useUpdateProgress } from "../data/mutations/useUpdateProgress";

interface Props {
  youtubeId: string;
  videoId: number;
  startAt: number;
  onTimeUpdate: (seconds: number) => void;
}

declare global {
  interface Window {
    YT: {
      Player: new (el: HTMLElement, opts: object) => YTPlayer;
      PlayerState: { PLAYING: number };
    };
    onYouTubeIframeAPIReady?: () => void;
  }
}

interface YTPlayer {
  getCurrentTime(): number;
  getDuration(): number;
  destroy(): void;
}

export function VideoPlayer({ youtubeId, videoId, startAt, onTimeUpdate }: Props) {
  const containerRef = useRef<HTMLDivElement>(null);
  const playerRef = useRef<YTPlayer | null>(null);
  const intervalRef = useRef<ReturnType<typeof setInterval> | null>(null);
  const lastSavedRef = useRef<number>(0);
  const { mutate: saveProgress } = useUpdateProgress();

  const startAtRef = useRef(startAt);
  const saveRef = useRef<(currentTime: number, duration: number) => void>();

  const save = useCallback(
    (currentTime: number, duration: number) => {
      if (currentTime - lastSavedRef.current < 5) return;
      lastSavedRef.current = currentTime;
      const completed = duration > 0 && currentTime >= duration - 5;
      saveProgress({ videoId, watched_until: currentTime, completed });
      onTimeUpdate(currentTime);
    },
    [videoId, saveProgress, onTimeUpdate]
  );

  saveRef.current = save;

  useEffect(() => {
    const initPlayer = () => {
      if (!containerRef.current) return;
      playerRef.current = new window.YT.Player(containerRef.current, {
        videoId: youtubeId,
        playerVars: { start: Math.floor(startAtRef.current), rel: 0, modestbranding: 1 },
        events: {
          onStateChange: (e: { data: number }) => {
            if (e.data === window.YT.PlayerState.PLAYING) {
              if (intervalRef.current) clearInterval(intervalRef.current);
              intervalRef.current = setInterval(() => {
                if (!playerRef.current) return;
                saveRef.current?.(playerRef.current.getCurrentTime(), playerRef.current.getDuration());
              }, 5000);
            } else {
              if (intervalRef.current) {
                clearInterval(intervalRef.current);
                intervalRef.current = null;
              }
              if (playerRef.current) {
                const t = playerRef.current.getCurrentTime();
                if (t > 0) saveRef.current?.(t, playerRef.current.getDuration());
              }
            }
          },
        },
      });
    };

    if (window.YT?.Player) {
      initPlayer();
    } else {
      window.onYouTubeIframeAPIReady = initPlayer;
      if (!document.getElementById("yt-api-script")) {
        const tag = document.createElement("script");
        tag.id = "yt-api-script";
        tag.src = "https://www.youtube.com/iframe_api";
        document.head.appendChild(tag);
      }
    }

    return () => {
      if (intervalRef.current) clearInterval(intervalRef.current);
      playerRef.current?.destroy();
    };
  }, [youtubeId]);

  return (
    <Box sx={{ position: "relative", width: "100%", aspectRatio: "16/9", bgcolor: "black", borderRadius: 2, overflow: "hidden" }}>
      <div ref={containerRef} style={{ width: "100%", height: "100%" }} />
    </Box>
  );
}

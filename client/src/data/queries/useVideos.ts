import { useQuery } from "@tanstack/react-query";
import { api, type Video } from "../../lib/api";
import { useAuth } from "../../lib/auth";

export function useVideos(courseId?: number) {
  const { data: user } = useAuth();
  const path = courseId
    ? `/api/v1/videos?course_id=${courseId}`
    : "/api/v1/videos";

  return useQuery<Video[]>({
    queryKey: ["videos", courseId ?? "all"],
    queryFn: () => api<Video[]>(path),
    enabled: !!user,
  });
}

export function useVideo(videoId: number) {
  const { data: user } = useAuth();
  return useQuery<Video>({
    queryKey: ["video", videoId],
    queryFn: () => api<Video>(`/api/v1/videos/${videoId}`),
    enabled: !!user && !!videoId,
  });
}

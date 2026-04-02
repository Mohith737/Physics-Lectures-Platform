import { useMutation, useQueryClient } from "@tanstack/react-query";
import { api, type VideoProgress } from "../../lib/api";

interface ProgressInput {
  videoId: number;
  watched_until: number;
  completed: boolean;
}

export function useUpdateProgress() {
  const queryClient = useQueryClient();

  return useMutation<VideoProgress, Error, ProgressInput>({
    mutationFn: ({ videoId, watched_until, completed }) =>
      api<VideoProgress>(`/api/v1/progress/${videoId}`, {
        method: "POST",
        data: { watched_until, completed },
      }),
    onSuccess: (_, { videoId }) => {
      queryClient.invalidateQueries({ queryKey: ["video", videoId] });
      queryClient.invalidateQueries({ queryKey: ["videos"] });
    },
  });
}

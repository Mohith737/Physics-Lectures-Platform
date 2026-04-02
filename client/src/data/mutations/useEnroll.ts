import { useMutation, useQueryClient } from "@tanstack/react-query";
import { api, type Enrollment } from "../../lib/api";

export function useEnroll() {
  const queryClient = useQueryClient();

  return useMutation<Enrollment, Error, number>({
    mutationFn: (courseId) =>
      api<Enrollment>(`/api/v1/enrollments/${courseId}`, { method: "POST" }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["courses"] });
      queryClient.invalidateQueries({ queryKey: ["enrollments"] });
    },
  });
}

export function useUnenroll() {
  const queryClient = useQueryClient();

  return useMutation<void, Error, number>({
    mutationFn: (courseId) =>
      api<void>(`/api/v1/enrollments/${courseId}`, { method: "DELETE" }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["courses"] });
      queryClient.invalidateQueries({ queryKey: ["enrollments"] });
    },
  });
}

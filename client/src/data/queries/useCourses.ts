import { useQuery } from "@tanstack/react-query";
import { api, type Course } from "../../lib/api";
import { useAuth } from "../../lib/auth";

export function useCourses() {
  const { data: user } = useAuth();
  return useQuery<Course[]>({
    queryKey: ["courses"],
    queryFn: () => api<Course[]>("/api/v1/courses"),
    enabled: !!user,
  });
}

export function useCourse(courseId: number) {
  const { data: user } = useAuth();
  return useQuery<Course>({
    queryKey: ["course", courseId],
    queryFn: () => api<Course>(`/api/v1/courses/${courseId}`),
    enabled: !!user && !!courseId,
  });
}

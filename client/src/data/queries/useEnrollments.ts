import { useQuery } from "@tanstack/react-query";
import { api, type Enrollment } from "../../lib/api";
import { useAuth } from "../../lib/auth";

export function useEnrollments() {
  const { data: user } = useAuth();
  return useQuery<Enrollment[]>({
    queryKey: ["enrollments"],
    queryFn: () => api<Enrollment[]>("/api/v1/enrollments"),
    enabled: !!user,
  });
}

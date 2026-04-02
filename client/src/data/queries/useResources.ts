import { useQuery } from "@tanstack/react-query";
import { api, type Resource } from "../../lib/api";
import { useAuth } from "../../lib/auth";

export function useResources() {
  const { data: user } = useAuth();
  return useQuery<Resource[]>({
    queryKey: ["resources"],
    queryFn: () => api<Resource[]>("/api/v1/resources"),
    enabled: !!user,
  });
}

import { useQuery } from "@tanstack/react-query";
import { type User } from "./api";
import client from "./api";

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export async function loginWithPassword(username: string, password: string): Promise<User> {
  const res = await client.post<AuthResponse>("/auth/login", { username, password });
  localStorage.setItem("token", res.data.access_token);
  localStorage.setItem("user", JSON.stringify(res.data.user));
  return res.data.user;
}

export function logout(): void {
  localStorage.removeItem("token");
  localStorage.removeItem("user");
}

export function useAuth() {
  return useQuery<User | null>({
    queryKey: ["auth-user"],
    queryFn: () => {
      const stored = localStorage.getItem("user");
      return stored ? (JSON.parse(stored) as User) : null;
    },
    staleTime: Infinity,
  });
}

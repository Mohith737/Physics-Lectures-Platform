import axios from "axios";

const BASE_URL = import.meta.env.VITE_API_URL ?? "";

const client = axios.create({ baseURL: BASE_URL });

client.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

export async function api<T>(path: string, options?: { method?: string; data?: unknown }): Promise<T> {
  const res = await client.request<T>({
    url: path,
    method: options?.method ?? "GET",
    data: options?.data,
  });
  return res.data;
}

export interface User {
  id: number;
  username: string;
  email: string;
  full_name: string | null;
}

export interface Course {
  id: number;
  title: string;
  description: string | null;
  thumbnail_url: string | null;
  video_count: number;
  is_enrolled: boolean;
}

export interface Enrollment {
  id: number;
  course_id: number;
  course_title: string;
  enrolled_at: string;
}

export interface Video {
  id: number;
  youtube_id: string;
  title: string;
  description: string | null;
  duration: number;
  order_index: number;
  course_id: number;
  transcript_file: string | null;
  watched_until: number;
  completed: boolean;
}

export interface VideoProgress {
  video_id: number;
  watched_until: number;
  completed: boolean;
  updated_at: string;
}

export interface Resource {
  id: number;
  title: string;
  filename: string;
  description: string | null;
  file_type: string;
  video_id: number | null;
}

export function formatDuration(seconds: number): string {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  const s = Math.floor(seconds % 60);
  if (h > 0) return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  return `${m}:${String(s).padStart(2, "0")}`;
}

export default client;

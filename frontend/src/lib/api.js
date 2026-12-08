import axios from "axios"

export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000"

export const api = axios.create({
  baseURL: API_BASE_URL,
})

export function formatApiError(err, fallback = "Could not connect to API.") {
  const detail = err?.response?.data?.detail
  if (typeof detail === "string" && detail.trim()) return detail
  if (Array.isArray(detail) && detail.length > 0) {
    const msgs = detail.map((item) => item?.msg).filter(Boolean)
    if (msgs.length > 0) return msgs.join("; ")
  }
  return fallback
}


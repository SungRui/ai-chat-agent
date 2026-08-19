import axios from 'axios'
import type { TraceTimeline, TraceResponse } from '@/types/trace'

// 创建 axios 实例
const request = axios.create({
  // FastAPI 地址
  baseURL: import.meta.env.VITE_API_BASE_URL, // api 的 base_url
  timeout: 10000 // 请求超时时间
})

// 获取 Agent Trace 时间线
export function getTraceTimeline(traceId: string) {
  return request.get<TraceTimeline>(`/api/traces/${traceId}/timeline`)
}

// 获取 Agent 完整 Trace
export function getTrace(runId: string) {
  return request.get<TraceResponse>(`/api/traces/${runId}`)
}

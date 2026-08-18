import axios from 'axios'

// 创建 axios 实例
const request = axios.create({
  // FastAPI 地址
  baseURL: import.meta.env.VITE_API_BASE_URL, // api 的 base_url
  timeout: 10000 // 请求超时时间
})

// 获取 Agent Trace 时间线
export function getTraceTimeline(traceId: string) {
  return request.get(`/api/traces/${traceId}/timeline`)
}

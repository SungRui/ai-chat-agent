export interface TraceEvent {
  step: number
  event: string
  type: string
  description: string
}

export interface TraceTimeline {
  run_id: string
  timeline: TraceEvent[]
}

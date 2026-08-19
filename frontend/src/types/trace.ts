export type TraceEventType =
  | 'run_started'
  | 'memory_loaded'
  | 'llm_called'
  | 'llm_response'
  | 'tool_call_requested'
  | 'tool_executed'
  | 'tool_failed'
  | 'recovery_started'
  | 'recovery_action'
  | 'final_answer'
  | 'run_finished'

export type MemoryMessageRole = 'system' | 'user' | 'assistant' | 'tool'

export interface ToolCall {
  id: string
  type: string
  function: {
    name: string
    arguments: string
  }
}

export interface MemoryMessage {
  role: MemoryMessageRole
  content: string | null
  tool_call_id?: string
  tool_calls?: ToolCall[]
  name?: string
}

export interface RunStartedData {
  session_id: string
  message: string
}

export interface MemoryLoadedData {
  message_count: number
  messages: MemoryMessage[]
}

export interface LlmCalledData {
  iteration: number
}

export interface LlmResponseData {
  iteration: number
  has_tool_calls: boolean
  tool_call_count: number
  tool_calls?: ToolCall[]
  content?: string | null
}

export interface ToolCallRequestedData {
  iteration: number
  tool_call_id: string
  tool_name: string
  arguments: string | Record<string, unknown>
}

export interface ToolExecutedData {
  iteration: number
  tool_call_id: string
  tool_name: string
  success: boolean
  arguments?: string | Record<string, unknown>
  result?: unknown
}

export interface ToolFailedData {
  iteration: number
  tool_call_id: string
  tool_name: string
  arguments?: string | Record<string, unknown>
  error: string
}

export interface RecoveryStartedData {
  iteration: number
  tool_name: string
}

export interface RecoveryActionData {
  iteration: number
  action: string
}

export interface FinalAnswerData {
  status: string
  answer: string
}

export interface RunFinishedData {
  status: string
  iteration: number
}

export interface TraceEventDataMap {
  run_started: RunStartedData
  memory_loaded: MemoryLoadedData
  llm_called: LlmCalledData
  llm_response: LlmResponseData
  tool_call_requested: ToolCallRequestedData
  tool_executed: ToolExecutedData
  tool_failed: ToolFailedData
  recovery_started: RecoveryStartedData
  recovery_action: RecoveryActionData
  final_answer: FinalAnswerData
  run_finished: RunFinishedData
}

export type TimelineEvent =
  | {
      step: number
      event: 'run_started'
      type: 'SYSTEM'
      description: string
      data: RunStartedData
    }
  | {
      step: number
      event: 'memory_loaded'
      type: 'MEMORY'
      description: string
      data: MemoryLoadedData
    }
  | {
      step: number
      event: 'llm_called'
      type: 'LLM'
      description: string
      data: LlmCalledData
    }
  | {
      step: number
      event: 'llm_response'
      type: 'LLM'
      description: string
      data: LlmResponseData
    }
  | {
      step: number
      event: 'tool_call_requested'
      type: 'TOOL'
      description: string
      data: ToolCallRequestedData
    }
  | {
      step: number
      event: 'tool_executed'
      type: 'TOOL'
      description: string
      data: ToolExecutedData
    }
  | {
      step: number
      event: 'tool_failed'
      type: 'TOOL'
      description: string
      data: ToolFailedData
    }
  | {
      step: number
      event: 'recovery_started'
      type: 'RECOVERY'
      description: string
      data: RecoveryStartedData
    }
  | {
      step: number
      event: 'recovery_action'
      type: 'RECOVERY'
      description: string
      data: RecoveryActionData
    }
  | {
      step: number
      event: 'final_answer'
      type: 'OUTPUT'
      description: string
      data: FinalAnswerData
    }
  | {
      step: number
      event: 'run_finished'
      type: 'SYSTEM'
      description: string
      data: RunFinishedData
    }

export interface TraceTimeline {
  run_id: string
  timeline: TimelineEvent[]
}

export interface RunInfo {
  run_id: string
  session_id: string
  status: string
  started_at: string
  finished_at: string | null
}

export type TraceEvent =
  | {
      event_id: string
      run_id: string
      event_type: 'run_started'
      timestamp: string
      data: RunStartedData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'memory_loaded'
      timestamp: string
      data: MemoryLoadedData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'llm_called'
      timestamp: string
      data: LlmCalledData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'llm_response'
      timestamp: string
      data: LlmResponseData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'tool_call_requested'
      timestamp: string
      data: ToolCallRequestedData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'tool_executed'
      timestamp: string
      data: ToolExecutedData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'tool_failed'
      timestamp: string
      data: ToolFailedData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'recovery_started'
      timestamp: string
      data: RecoveryStartedData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'recovery_action'
      timestamp: string
      data: RecoveryActionData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'final_answer'
      timestamp: string
      data: FinalAnswerData
    }
  | {
      event_id: string
      run_id: string
      event_type: 'run_finished'
      timestamp: string
      data: RunFinishedData
    }

export interface TraceResponse {
  run: RunInfo
  events: TraceEvent[]
}

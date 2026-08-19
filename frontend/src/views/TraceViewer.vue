<script setup lang="ts">
import { computed, ref } from 'vue'
import { getTraceTimeline, getTrace } from '@/api/trace'
import TraceTimeline from '@/components/TraceTimeline.vue'
import type { TimelineEvent, RunInfo, MemoryMessage } from '@/types/trace'

const runId = ref('831d3c11-c98a-4de8-aa2a-74995dff8b14')
const timeline = ref<TimelineEvent[]>([])
const runInfo = ref<RunInfo | null>(null)
const loading = ref(false)
async function loadTrace() {
  loading.value = true
  try {
    const [traceRes, timelineRes] = await Promise.all([getTrace(runId.value), getTraceTimeline(runId.value)])
    runInfo.value = traceRes.data.run
    timeline.value = timelineRes.data.timeline
  } finally {
    loading.value = false
  }
}

const iterationCount = computed(() => {
  return Math.max(
    ...timeline.value.filter((event) => event.event === 'llm_called').map((event) => Number(event.data.iteration ?? 0)),
    0
  )
})

const llmCallCount = computed(() => {
  return timeline.value.filter((event) => event.event === 'llm_called').length
})

const toolCallCount = computed(() => {
  return timeline.value.filter((event) => event.event === 'tool_call_requested').length
})

const toolSuccessCount = computed(() => {
  return timeline.value.filter((event) => event.event === 'tool_executed' && event.data.success === true).length
})

const recoveryCount = computed(() => {
  return timeline.value.filter((event) => event.event === 'recovery_started').length
})

const duration = computed(() => {
  if (!runInfo.value?.started_at || !runInfo.value?.finished_at) {
    return '-'
  }

  const start = new Date(runInfo.value.started_at).getTime()
  const end = new Date(runInfo.value.finished_at).getTime()
  const seconds = (end - start) / 1000

  return `${seconds.toFixed(2)}s`
})

const selectedEvent = ref<TimelineEvent | null>(null)

const selectTimeline = (timeline: TimelineEvent) => {
  selectedEvent.value = timeline
}

function formatData(data: unknown) {
  return JSON.stringify(data, null, 2)
}
function isToolExecuted(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'tool_executed' }> {
  return event.event === 'tool_executed'
}
function isToolRequested(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'tool_call_requested' }> {
  return event.event === 'tool_call_requested'
}
function isToolFailed(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'tool_failed' }> {
  return event.event === 'tool_failed'
}
function isLlmCalled(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'llm_called' }> {
  return event.event === 'llm_called'
}
function isLlmResponse(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'llm_response' }> {
  return event.event === 'llm_response'
}
function formatToolCalls(toolCalls: unknown) {
  return JSON.stringify(toolCalls, null, 2)
}
function isRecoveryStarted(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'recovery_started' }> {
  return event.event === 'recovery_started'
}
function isRecoveryAction(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'recovery_action' }> {
  return event.event === 'recovery_action'
}
function isMemoryLoaded(event: TimelineEvent): event is Extract<TimelineEvent, { event: 'memory_loaded' }> {
  return event.event === 'memory_loaded'
}
function getMemoryMessages(event: TimelineEvent): MemoryMessage[] {
  if (!isMemoryLoaded(event)) {
    return []
  }

  return event.data.messages
}
function getMessageCount(event: TimelineEvent): number {
  if (!isMemoryLoaded(event)) {
    return 0
  }

  return event.data.message_count
}
</script>
<template>
  <div class="trace-page">
    <div class="page-header">
      <div>
        <h1>Agent Trace Viewer</h1>

        <p>Visualize Agent execution timeline</p>
      </div>
    </div>

    <div class="toolbar">
      <input v-model="runId" placeholder="Enter Run ID" />

      <button @click="loadTrace" :disabled="loading">
        {{ loading ? 'Loading...' : 'Load Trace' }}
      </button>
    </div>

    <div class="content-layout">
      <div class="timeline-container">
        <h2>Execution Timeline</h2>
        <div class="run-summary">
          <div class="summary-header">
            <div>
              <h2>Agent Run</h2>

              <div class="run-id">
                {{ runInfo?.run_id }}
              </div>
            </div>

            <div v-if="runInfo" class="status" :class="`status-${runInfo.status}`">
              ● {{ runInfo.status.toUpperCase() }}
            </div>
          </div>

          <div class="summary-grid">
            <div class="summary-item">
              <span>Duration</span>
              <strong>{{ duration }}</strong>
            </div>

            <div class="summary-item">
              <span>Iterations</span>
              <strong>{{ iterationCount }}</strong>
            </div>

            <div class="summary-item">
              <span>LLM Calls</span>
              <strong>{{ llmCallCount }}</strong>
            </div>

            <div class="summary-item">
              <span>Tool Calls</span>
              <strong>{{ toolCallCount }}</strong>
            </div>

            <div class="summary-item">
              <span>Tool Success</span>
              <strong>{{ toolSuccessCount }}</strong>
            </div>

            <div class="summary-item">
              <span>Recovery</span>
              <strong>{{ recoveryCount }}</strong>
            </div>
          </div>
        </div>

        <TraceTimeline :timeline="timeline" @select="selectTimeline" />
      </div>

      <div v-if="selectedEvent" class="detail-panel">
        <h2>Trace Detail</h2>

        <div class="detail-row">
          <span> Step </span>

          <strong>
            {{ selectedEvent.step }}
          </strong>
        </div>

        <div class="detail-row">
          <span> Type </span>

          <strong>
            {{ selectedEvent.type }}
          </strong>
        </div>

        <div class="detail-row">
          <span> Event </span>

          <strong>
            {{ selectedEvent.event }}
          </strong>
        </div>

        <div class="description-section">
          <div class="label">Description</div>

          <div class="description">
            {{ selectedEvent.description }}
          </div>
        </div>

        <div class="data-section">
          <div v-if="isToolExecuted(selectedEvent)" class="tool-detail">
            <h3>🔧 Tool Execution</h3>
            <div class="detail-row">
              <span> Tool </span>

              <strong>
                {{ selectedEvent.data.tool_name as string }}
              </strong>
            </div>
            <div class="detail-row">
              <span> Status </span>

              <strong :class="selectedEvent.data.success ? 'success' : 'failed'">
                {{ selectedEvent.data.success ? '✓ SUCCESS' : '✕ FAILED' }}
              </strong>
            </div>
            <div class="data-block">
              <div class="label">Arguments</div>

              <pre class="json-data">{{ formatData(selectedEvent.data.arguments) }}</pre>
            </div>
            <div class="data-block">
              <div class="label">Result</div>

              <pre class="result-data">{{ String(selectedEvent.data.result) }}</pre>
            </div>
            <div class="detail-row">
              <span> Tool Call ID </span>

              <code>
                {{ selectedEvent.data.tool_call_id as string }}
              </code>
            </div>
          </div>
          <!-- LLM Called -->
          <div v-if="isLlmCalled(selectedEvent)" class="llm-detail">
            <h3>🤖 LLM Reasoning</h3>

            <div class="detail-row">
              <span> Iteration </span>

              <strong>
                {{ selectedEvent.data.iteration as number }}
              </strong>
            </div>

            <div class="detail-row">
              <span> Context Messages </span>

              <strong>
                {{ getMessageCount(selectedEvent) }}
              </strong>
            </div>
          </div>
          <!-- LLM Response -->
          <div v-else-if="isLlmResponse(selectedEvent)" class="llm-detail">
            <h3>🤖 LLM Decision</h3>

            <div class="detail-row">
              <span> Iteration </span>

              <strong>
                {{ selectedEvent.data.iteration as number }}
              </strong>
            </div>

            <div class="detail-row">
              <span> Decision </span>

              <strong :class="selectedEvent.data.has_tool_calls ? 'tool-decision' : 'final-decision'">
                {{ selectedEvent.data.has_tool_calls ? '🔧 CALL TOOL' : '✓ FINAL RESPONSE' }}
              </strong>
            </div>

            <div v-if="selectedEvent.data.has_tool_calls" class="data-block">
              <div class="label">Tool Calls</div>

              <div class="tool-call-count">
                {{ selectedEvent.data.tool_call_count as number }}
              </div>
            </div>

            <div v-if="selectedEvent.data.has_tool_calls" class="data-block">
              <div class="label">Tool Calls Detail</div>

              <pre class="json-data">{{ formatToolCalls(selectedEvent.data.tool_calls) }}</pre>
            </div>

            <div v-else-if="selectedEvent.data.content" class="data-block">
              <div class="label">Response</div>

              <div class="llm-content">
                {{ selectedEvent.data.content as string }}
              </div>
            </div>
          </div>
          <!-- Tool Failed -->
          <div v-else-if="isToolFailed(selectedEvent)" class="tool-detail">
            <h3>❌ Tool Execution Failed</h3>

            <div class="detail-row">
              <span> Tool </span>

              <strong>
                {{ selectedEvent.data.tool_name as string }}
              </strong>
            </div>

            <div class="detail-row">
              <span> Iteration </span>

              <strong>
                {{ selectedEvent.data.iteration as number }}
              </strong>
            </div>

            <div class="data-block">
              <div class="label">Arguments</div>

              <pre class="json-data">{{ formatData(selectedEvent.data.arguments) }}</pre>
            </div>

            <div class="data-block">
              <div class="label">Error</div>

              <div class="error-message">
                {{ selectedEvent.data.error as string }}
              </div>
            </div>

            <div class="detail-row">
              <span> Tool Call ID </span>

              <code>
                {{ selectedEvent.data.tool_call_id as string }}
              </code>
            </div>
          </div>
          <!-- Tool Requested -->
          <div v-else-if="isToolRequested(selectedEvent)" class="tool-detail">
            <h3>🔧 Tool Call</h3>
            <div class="detail-row">
              <span> Tool </span>

              <strong>
                {{ selectedEvent.data.tool_name as string }}
              </strong>
            </div>
            <div class="data-block">
              <div class="label">Arguments</div>

              <pre class="json-data">{{ formatData(selectedEvent.data.arguments) }}</pre>
            </div>
            <div class="detail-row">
              <span> Tool Call ID </span>

              <code>
                {{ selectedEvent.data.tool_call_id as string }}
              </code>
            </div>
          </div>
          <!-- Recovery Started -->
          <div v-else-if="isRecoveryStarted(selectedEvent)" class="recovery-detail">
            <h3>🔄 Recovery Started</h3>

            <div class="detail-row">
              <span> Iteration </span>

              <strong>
                {{ selectedEvent.data.iteration as number }}
              </strong>
            </div>

            <div class="detail-row">
              <span> Tool </span>

              <strong>
                {{ selectedEvent.data.tool_name as string }}
              </strong>
            </div>

            <div class="recovery-message">
              Agent detected a tool execution failure and started the recovery process.
            </div>
          </div>
          <!-- Recovery Action -->
          <div v-else-if="isRecoveryAction(selectedEvent)" class="recovery-detail">
            <h3>🔄 Recovery Action</h3>

            <div class="detail-row">
              <span> Iteration </span>

              <strong>
                {{ selectedEvent.data.iteration as number }}
              </strong>
            </div>

            <div class="detail-row">
              <span> Action </span>

              <strong class="recovery-action">
                {{ selectedEvent.data.action as string }}
              </strong>
            </div>
          </div>

          <!-- Memory Loaded -->
          <div v-else-if="isMemoryLoaded(selectedEvent)" class="memory-detail">
            <div class="detail-title">🧠 Conversation Memory</div>

            <div class="memory-summary">
              <span>Messages Loaded</span>

              <strong>
                {{ getMessageCount(selectedEvent) }}
              </strong>
            </div>

            <div class="memory-list">
              <div v-for="(message, index) in getMemoryMessages(selectedEvent)" :key="index" class="memory-message">
                <div class="memory-message-header">
                  <span class="message-index"> #{{ index + 1 }} </span>

                  <span class="message-role">
                    {{ message.role.toUpperCase() }}
                  </span>

                  <span v-if="message.name" class="message-tool">
                    {{ message.name }}
                  </span>
                </div>

                <!-- 普通消息 -->
                <div v-if="message.content" class="message-content">
                  {{ message.content }}
                </div>

                <!-- Tool Call -->
                <div v-if="message.tool_calls?.length" class="tool-call-detail">
                  <div class="tool-call-title">🔧 Tool Call</div>

                  <div v-for="toolCall in message.tool_calls" :key="toolCall.id" class="tool-call-item">
                    <div class="tool-name">
                      {{ toolCall.function.name }}
                    </div>

                    <pre>{{ toolCall.function.arguments }}</pre>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<style scoped>
.trace-page {
  max-width: 1000px;
  margin: 0 auto;
  padding: 40px;
  background: #f5f7fa;
  min-height: 100vh;
}

.page-header h1 {
  margin: 0;
  font-size: 32px;
}

.page-header p {
  margin-top: 8px;
  color: #909399;
}

.toolbar {
  margin-top: 30px;
  display: flex;
  gap: 10px;
}

.toolbar input {
  flex: 1;
  height: 40px;
  padding: 0 12px;
  border: 1px solid #dcdfe6;
  border-radius: 6px;
  font-size: 14px;
}

.toolbar button {
  padding: 0 20px;
  border: none;
  border-radius: 6px;
  background: #409eff;
  color: white;
  cursor: pointer;
}

.content-layout {
  display: grid;
  grid-template-columns: 1fr 320px;
  gap: 20px;
  align-items: start;
}

.detail-panel {
  margin-top: 30px;
  position: sticky;
  top: 20px;
  padding: 24px;
  background: white;
  border-radius: 10px;
  border: 1px solid #ebeef5;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
}

.detail-panel h2 {
  margin-top: 0;
  margin-bottom: 25px;
}

.detail-row {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding: 12px 0;
  border-bottom: 1px solid #f2f2f2;
}

.detail-row span {
  font-size: 12px;
  color: #909399;
}

.detail-row strong {
  font-size: 14px;
}

.description-section {
  margin-top: 20px;
}

.data-section {
  margin-top: 24px;
}

.json-data {
  margin-top: 10px;
  padding: 15px;
  background: #f5f7fa;
  border-radius: 6px;
  font-size: 12px;
  line-height: 1.6;
  white-space: pre-wrap;
  word-break: break-word;
  overflow-x: auto;
}

.label {
  font-size: 12px;
  color: #909399;
  margin-bottom: 8px;
}

.description {
  line-height: 1.6;
  color: #606266;
}

.run-summary {
  margin-bottom: 24px;
  padding: 24px;

  background: #ffffff;
  border: 1px solid #ebeef5;
  border-radius: 10px;
}

.summary-header {
  display: flex;
  align-items: center;
  justify-content: space-between;

  margin-bottom: 24px;
}

.summary-header h2 {
  margin: 0 0 6px;
}

.run-id {
  color: #909399;
  font-size: 12px;
  font-family: monospace;
}

.summary-grid {
  display: grid;

  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));

  gap: 16px;
}

.summary-item {
  padding: 16px;

  background: #f5f7fa;

  border-radius: 8px;
}

.summary-item span {
  display: block;

  margin-bottom: 8px;

  color: #909399;

  font-size: 13px;
}

.summary-item strong {
  font-size: 20px;
}

.status {
  padding: 6px 12px;

  border-radius: 20px;

  font-size: 13px;
  font-weight: 600;
}

.status-completed {
  color: #67c23a;
  background: #f0f9eb;
}

.status-failed {
  color: #f56c6c;
  background: #fef0f0;
}

.status-running {
  color: #409eff;
  background: #ecf5ff;
}

.status-max_iterations {
  color: #e6a23c;
  background: #fdf6ec;
}

.timeline-container {
  margin-top: 30px;
  padding: 25px;
  background: white;
  border-radius: 10px;
}

.timeline-container h2 {
  margin-top: 0;
  margin-bottom: 25px;
  font-size: 20px;
}
.tool-detail h3 {
  margin-top: 0;
  margin-bottom: 24px;
}
.success {
  color: #67c23a;
}
.failed {
  color: #f56c6c;
}
.data-block {
  margin-top: 20px;
}
.result-data {
  margin-top: 8px;
  padding: 12px;
  background: #f0f9eb;
  border-radius: 6px;
  font-family: monospace;
  font-size: 14px;
}
code {
  display: block;
  margin-top: 6px;
  padding: 8px;
  background: #f5f7fa;
  border-radius: 4px;
  font-size: 11px;
  word-break: break-all;
}
.llm-detail h3 {
  margin-top: 0;
  margin-bottom: 24px;
}
.tool-decision {
  color: #409eff;
}
.final-decision {
  color: #67c23a;
}
.tool-call-count {
  margin-top: 8px;
  font-size: 20px;
  font-weight: 600;
}
.llm-content {
  margin-top: 8px;
  padding: 12px;
  background: #f5f7fa;
  border-radius: 6px;
  line-height: 1.6;
  white-space: pre-wrap;
}
.recovery-detail h3 {
  margin-top: 0;
  margin-bottom: 24px;
}
.recovery-action {
  color: #e6a23c;
}
.recovery-message {
  margin-top: 20px;
  padding: 12px;
  background: #fdf6ec;
  border-radius: 6px;
  line-height: 1.6;
}
.memory-detail {
  margin-top: 20px;
}

.detail-title {
  margin-bottom: 16px;

  font-size: 18px;
  font-weight: 600;
}

.memory-summary {
  display: flex;
  justify-content: space-between;
  align-items: center;

  padding: 12px 16px;

  margin-bottom: 16px;

  background: #f5f7fa;

  border-radius: 8px;
}

.memory-summary span {
  color: #606266;
}

.memory-summary strong {
  font-size: 20px;
}

.memory-list {
  display: flex;
  flex-direction: column;

  gap: 12px;
}

.memory-message {
  padding: 16px;

  border: 1px solid #ebeef5;

  border-radius: 8px;

  background: #ffffff;
}

.memory-message-header {
  display: flex;
  align-items: center;

  gap: 10px;

  margin-bottom: 12px;
}

.message-index {
  color: #909399;

  font-size: 12px;
}

.message-role {
  font-size: 12px;
  font-weight: 600;
}

.message-tool {
  padding: 3px 8px;
  background: #f0f9eb;
  color: #67c23a;
  border-radius: 4px;
  font-size: 12px;
}

.message-content {
  white-space: pre-wrap;
  line-height: 1.6;
  color: #303133;
}

.tool-call-detail {
  padding: 12px;
  background: #f8f9fb;
  border-radius: 6px;
}

.tool-call-title {
  margin-bottom: 8px;
  font-size: 13px;
  font-weight: 600;
}

.tool-call-item {
  margin-top: 8px;
}

.tool-name {
  margin-bottom: 6px;
  font-family: monospace;
  font-weight: 600;
}

.tool-call-item pre {
  margin: 0;
  padding: 10px;
  background: #ffffff;
  border-radius: 4px;
  font-size: 12px;
  white-space: pre-wrap;
  word-break: break-word;
}
</style>

<script setup lang="ts">
import { ref } from 'vue'
import { getTraceTimeline } from '../api/trace'
import TraceTimeline from '../components/TraceTimeline.vue'

interface TimelineEvent {
  step: number
  event: string
  type: string
  description: string
}

const runId = ref('8bd34685-0783-4e9d-88cd-bceb05fdeb83')
const timeline = ref<TimelineEvent[]>([])
const loading = ref(false)
async function loadTrace() {
  loading.value = true
  try {
    const res = await getTraceTimeline(runId.value)
    timeline.value = res.data.timeline
  } finally {
    loading.value = false
  }
}
const selectedEvent = ref<TimelineEvent | null>(null)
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

        <TraceTimeline :timeline="timeline" @select="selectedEvent = $event" />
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

.label {
  font-size: 12px;
  color: #909399;
  margin-bottom: 8px;
}

.description {
  line-height: 1.6;
  color: #606266;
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
</style>

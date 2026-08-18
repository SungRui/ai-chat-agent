<script setup lang="ts">
interface TimelineEvent {
  step: number
  event: string
  type: string
  description: string
}
defineProps<{
  item: TimelineEvent
}>()
const emit = defineEmits<{ select: [item: TimelineEvent] }>()
function getIcon(type: string) {
  const icons: Record<string, string> = {
    SYSTEM: '🚀',
    MEMORY: '🧠',
    LLM: '🤖',
    TOOL: '🔧',
    OUTPUT: '📤'
  }

  return icons[type] ?? '●'
}
function getTypeClass(type: string) {
  return `type-${type.toLowerCase()}`
}
</script>
<template>
  <div class="trace-node" :class="getTypeClass(item.type)" @click="emit('select', item)">
    <div class="timeline-line">
      <div class="node-icon">
        {{ getIcon(item.type) }}
      </div>
    </div>

    <div class="node-content">
      <div class="node-header">
        <span class="step"> Step {{ item.step }} </span>

        <span class="type">
          {{ item.type }}
        </span>
      </div>

      <div class="event-name">
        {{ item.event }}
      </div>

      <div class="description">
        {{ item.description }}
      </div>
    </div>
  </div>
</template>

<style scoped>
.trace-node {
  display: flex;
  position: relative;
  min-height: 110px;
  cursor: pointer;
}

.timeline-line {
  width: 60px;
  display: flex;
  justify-content: center;
  position: relative;
}

.timeline-line::after {
  content: '';
  position: absolute;
  top: 42px;
  bottom: -20px;
  width: 2px;
  background: #dcdfe6;
}

.trace-node:last-child .timeline-line::after {
  display: none;
}

.node-icon {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: white;
  border: 2px solid #dcdfe6;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  position: relative;
  z-index: 1;
}

.node-content {
  flex: 1;
  margin-left: 15px;
  margin-bottom: 20px;
  padding: 18px 20px;
  border: 1px solid #ebeef5;
  border-radius: 8px;
  background: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
  transition: all 0.2s;
}

.trace-node:hover .node-content {
  border-color: #409eff;
  box-shadow: 0 4px 12px rgba(64, 158, 255, 0.15);
}

.node-header {
  display: flex;
  align-items: center;
  gap: 10px;
}

.step {
  color: #909399;
  font-size: 13px;
}

.type {
  font-size: 12px;
  font-weight: 600;
  padding: 3px 8px;
  border-radius: 4px;
}

.event-name {
  margin-top: 10px;
  font-size: 16px;
  font-weight: 600;
}

.description {
  margin-top: 8px;
  color: #606266;
  font-size: 14px;
}

.type-system .type {
  background: #ecf5ff;
  color: #409eff;
}

.type-memory .type {
  background: #f0f9eb;
  color: #67c23a;
}

.type-llm .type {
  background: #f4ecff;
  color: #8e44ad;
}

.type-tool .type {
  background: #fdf6ec;
  color: #e6a23c;
}

.type-output .type {
  background: #fef0f0;
  color: #f56c6c;
}
</style>

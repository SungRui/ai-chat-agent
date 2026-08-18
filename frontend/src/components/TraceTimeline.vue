<script setup lang="ts">
import TraceNode from './TraceNode.vue'

interface TimelineEvent {
  step: number
  event: string
  type: string
  description: string
}
defineProps<{
  timeline: TimelineEvent[]
}>()
const emit = defineEmits<{ select: [item: TimelineEvent] }>()
function handleSelect(item: TimelineEvent) {
  emit('select', item)
}
</script>
<template>
  <TraceNode v-for="item in timeline" :key="item.step" :item="item" @select="handleSelect" />
</template>

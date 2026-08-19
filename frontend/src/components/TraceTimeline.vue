<script setup lang="ts">
import type { TimelineEvent } from '@/types/trace'
import TraceNode from '@/components/TraceNode.vue'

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

<template>
  <aside class="sidebar">
    <div class="sidebar-header">
      <h2>History</h2>
      <button class="new-btn" @click="$emit('new-summary')" aria-label="New Summary">+</button>
    </div>
    <div
      v-for="summary in summaries"
      :key="summary.id"
      @click="selectTab(summary.id)"
      :class="['tab', { active: summary.id === selectedId }]"
      tabindex="0"
      role="button"
      @keydown.enter="selectTab(summary.id)"
    >
      <div class="tab-title" :title="summary.title">{{ summary.title }}</div>
      <div class="tab-preview" :title="summary.preview">{{ summary.preview }}</div>
    </div>
  </aside>
</template>

<script setup>
import { defineProps, defineEmits } from 'vue';

const props = defineProps({
  summaries: Array,
  selectedId: [String, Number],
});

const emit = defineEmits(['tab-selected', 'new-summary']);

function selectTab(id) {
  if (id !== props.selectedId) {
    emit('tab-selected', id);
  }
}
</script>

<style scoped>
.sidebar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  border-bottom: 1px solid #333;
  color: #ccc;
}

.sidebar-header h2 {
  margin: 0;
  font-size: 1.2rem;
  font-weight: 600;
}

.new-btn {
  background-color: #3a3a3a;
  border: none;
  color: #e0e0e0;
  font-size: 1.8rem;
  line-height: 1;
  width: 32px;
  height: 32px;
  border-radius: 6px;
  cursor: pointer;
  transition: background-color 0.3s ease;
  flex-shrink: 0;
}

.new-btn:hover {
  background-color: #555;
}

@media (max-width: 768px) {
  .sidebar-header {
    padding: 12px;
  }
  
  .sidebar-header h2 {
    font-size: 1rem;
  }
  
  .new-btn {
    width: 28px;
    height: 28px;
    font-size: 1.5rem;
  }
}
</style>
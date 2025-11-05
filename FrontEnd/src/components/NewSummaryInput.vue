<template>
  <section>
    <h2>New Summary</h2>
    <textarea
      v-model="text"
      placeholder="Enter text to summarize..."
      :disabled="loading"
    ></textarea>
    <button @click="submit" :disabled="loading || !text.trim()">
      {{ loading ? "Summarizing..." : "Submit" }}
    </button>
    <p v-if="error" class="error">{{ error }}</p>
  </section>
</template>

<script setup>
import { ref } from 'vue';
import { createSummary } from '../store/index.js';

const text = ref('');
const loading = ref(false);
const error = ref('');

const emit = defineEmits(['summary-created']);

async function submit() {
  if (!text.value.trim()) return;
  loading.value = true;
  error.value = '';
  try {
    const newSummary = await createSummary(text.value);
    console.log(newSummary);
    emit('summary-created', newSummary);
    text.value = '';
  } catch (err) {
    error.value = err.response?.data?.message || err.message || 'Failed to create summary.';
  } finally {
    loading.value = false;
  }
}
</script>

<style scoped>
section {
  width: 100%;
  max-width: 800px;
  margin: 0 auto;
}

h2 {
  color: #e0e0e0;
  margin-bottom: 16px;
  font-size: 1.5rem;
}

textarea {
  width: 100%;
  min-height: 150px;
  background-color: #1e1e1e;
  border: 1px solid #333;
  color: #e0e0e0;
  padding: 12px;
  font-size: 1rem;
  border-radius: 6px;
  resize: vertical;
  font-family: inherit;
}

button {
  margin-top: 12px;
  background-color: #3a3a3a;
  border: none;
  color: #e0e0e0;
  padding: 10px 20px;
  font-size: 1rem;
  border-radius: 6px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

button:hover:not(:disabled) {
  background-color: #555;
}

.error {
  margin-top: 10px;
  color: #ff5555;
  font-weight: 600;
}

@media (max-width: 768px) {
  h2 {
    font-size: 1.2rem;
  }
  
  textarea {
    min-height: 120px;
    font-size: 0.95rem;
    padding: 10px;
  }
  
  button {
    padding: 8px 16px;
    font-size: 0.95rem;
  }
}
</style>
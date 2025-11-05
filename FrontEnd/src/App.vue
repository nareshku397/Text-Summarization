<template>
  <div id="app">
    <SidebarTabs
      :summaries="summaries"
      :selectedId="selectedSummaryId"
      @tab-selected="onTabSelected"
      @new-summary="onNewSummary"
    />
    <main class="main-content">
      <NewSummaryInput
        v-if="isNewSummaryMode"
        @summary-created="onSummaryCreated"
      />
      <SummaryDisplay
        v-else
        :summaryDetails="selectedSummaryDetails"
      />
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import SidebarTabs from './components/SidebarTabs.vue';
import SummaryDisplay from './components/SummaryDisplay.vue';
import NewSummaryInput from './components/NewSummaryInput.vue';
import { getAllSummaries, getSummaryDetails } from './store/index.js';

const summaries = ref([]);
const selectedSummaryId = ref(null);
const selectedSummaryDetails = ref(null);
const isNewSummaryMode = ref(true);

async function loadSummaries() {
  try {
    const data = await getAllSummaries();
    summaries.value = data;
  } catch (err) {
    console.error('Error loading summaries:', err);
  }
}

async function selectSummary(id) {
  selectedSummaryId.value = id;
  selectedSummaryDetails.value = null;
  isNewSummaryMode.value = false;
  try {
    const details = await getSummaryDetails(id);
    selectedSummaryDetails.value = details;
  } catch (err) {
    console.error('Error loading summary details:', err);
    selectedSummaryDetails.value = {
      originalText: '',
      summary: 'Failed to load summary details.',
    };
  }
}

function onTabSelected(id) {
  selectSummary(id);
}

function onNewSummary() {
  selectedSummaryId.value = null;
  selectedSummaryDetails.value = null;
  isNewSummaryMode.value = true;
}

function onSummaryCreated(newSummary) {
  summaries.value.unshift(newSummary);
  selectSummary(newSummary.id);
}

onMounted(() => {
  loadSummaries();
});
</script>

<style scoped>
#app {
  display: flex;
  height: 100vh;
  width: 100vw;
  overflow: hidden;
}

.main-content {
  flex-grow: 1;
  background-color: #181818;
  padding: 24px;
  overflow-y: auto;
}
</style>
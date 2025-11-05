<template>
  <section class="main-content" v-if="summaryDetails">
    <div class="summary-header">
      <h3>Summary Details</h3>
      <button class="pdf-btn" @click="generatePDF" aria-label="Download PDF">
        📄 PDF
      </button>
    </div>
    <div class="content-section">
      <h4>Original Text</h4>
      <pre>{{ summaryDetails.originalText }}</pre>
    </div>
    <div class="content-section">
      <h4>Summary</h4>
      <pre>{{ summaryDetails.summary }}</pre>
    </div>
  </section>
  <section class="main-content" v-else>
    <div class="loading">Select a summary from the left to view details.</div>
  </section>
</template>

<script setup>
import { defineProps } from 'vue';
import { jsPDF } from 'jspdf';

const props = defineProps({
  summaryDetails: {
    type: Object,
    default: null,
  },
});

function generatePDF() {
  if (!props.summaryDetails) return;

  const doc = new jsPDF();

  doc.setFontSize(18);
  doc.text('Summary Details', 14, 22);

  doc.setFontSize(14);
  doc.text('Original Text:', 14, 40);
  doc.setFontSize(12);

  // Split original text to fit page width
  const originalLines = doc.splitTextToSize(props.summaryDetails.originalText, 180);
  doc.text(originalLines, 14, 48);

  // Calculate new Y position after original text
  let y = 48 + originalLines.length * 7 + 10;

  doc.setFontSize(14);
  doc.text('Summary:', 14, y);
  y += 8;

  doc.setFontSize(12);
  const summaryLines = doc.splitTextToSize(props.summaryDetails.summary, 180);
  doc.text(summaryLines, 14, y);

  // Save file as summary_<timestamp>.pdf
  doc.save(`summary_${Date.now()}.pdf`);
}
</script>

<style scoped>
section {
  width: 100%;
  max-width: 1000px;
  margin: 0 auto;
}

.summary-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  color: #bbb;
}

.pdf-btn {
  background-color: #3a3a3a;
  border: none;
  color: #e0e0e0;
  padding: 6px 14px;
  font-size: 1rem;
  border-radius: 6px;
  cursor: pointer;
  transition: background-color 0.3s ease;
  white-space: nowrap;
}

.pdf-btn:hover {
  background-color: #555;
}

.content-section h4 {
  margin-bottom: 8px;
  color: #ccc;
}

@media (max-width: 768px) {
  .summary-header {
    flex-wrap: wrap;
    gap: 10px;
  }
  
  .summary-header h3 {
    font-size: 1.1rem;
  }
  
  .pdf-btn {
    padding: 5px 12px;
    font-size: 0.9rem;
  }
  
  .content-section h4 {
    font-size: 1rem;
  }
}
</style>
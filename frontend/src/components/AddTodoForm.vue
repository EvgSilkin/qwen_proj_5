<template>
  <div class="modal-overlay" @click.self="handleCancel">
    <div class="modal">
      <div class="modal-header">
        <h2>{{ editTask ? 'Редактировать задачу' : 'Новая задача' }}</h2>
        <button class="close-btn" @click="handleCancel">✕</button>
      </div>

      <form @submit.prevent="handleSubmit" class="form">
        <div class="input-wrapper">
          <input
            ref="inputRef"
            v-model="title"
            type="text"
            placeholder="Новая задача..."
            maxlength="200"
            class="task-input"
            autofocus
          />
          <span class="char-count">{{ title.length }}/200</span>
        </div>

        <div class="buttons">
          <button type="button" class="cancel-btn" @click="handleCancel">
            Отмена
          </button>
          <button
            type="submit"
            class="submit-btn"
            :disabled="!title.trim() || isSubmitting"
          >
            {{ isSubmitting ? '...' : (editTask ? 'Сохранить' : '➕ Добавить') }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'

const props = defineProps({
  editTask: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['submit', 'cancel'])

const title = ref(props.editTask?.title || '')
const isSubmitting = ref(false)
const inputRef = ref(null)

onMounted(async () => {
  // Фокус на поле ввода после монтирования
  await nextTick()
  if (inputRef.value) {
    inputRef.value.focus()
  }
})

function handleSubmit() {
  if (!title.value.trim() || isSubmitting.value) return
  
  isSubmitting.value = true
  emit('submit', title.value.trim())
}

function handleCancel() {
  if (!isSubmitting.value) {
    emit('cancel')
  }
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: flex-end;
  justify-content: center;
  z-index: 1000;
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.modal {
  width: 100%;
  max-width: 600px;
  background: var(--tg-theme-bg-color, #ffffff);
  border-radius: 16px 16px 0 0;
  padding: 20px;
  animation: slideUp 0.3s ease;
}

@keyframes slideUp {
  from {
    transform: translateY(100%);
  }
  to {
    transform: translateY(0);
  }
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.modal-header h2 {
  font-size: 18px;
  font-weight: 600;
  color: var(--tg-theme-text-color, #000000);
}

.close-btn {
  width: 32px;
  height: 32px;
  border: none;
  border-radius: 8px;
  background: transparent;
  color: var(--tg-theme-hint-color, #999999);
  font-size: 20px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.2s;
}

.close-btn:hover {
  background: var(--tg-theme-bg-color, #f0f0f0);
}

.form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.input-wrapper {
  position: relative;
}

.task-input {
  width: 100%;
  padding: 14px 16px;
  padding-right: 50px;
  border: 2px solid var(--tg-theme-hint-color, #e0e0e0);
  border-radius: 12px;
  font-size: 16px;
  color: var(--tg-theme-text-color, #000000);
  background: var(--tg-theme-bg-color, #ffffff);
  outline: none;
  transition: border-color 0.2s;
}

.task-input::placeholder {
  color: var(--tg-theme-hint-color, #999999);
}

.task-input:focus {
  border-color: var(--tg-theme-button-color, #3390ec);
}

.char-count {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 12px;
  color: var(--tg-theme-hint-color, #999999);
}

.buttons {
  display: flex;
  gap: 12px;
}

.cancel-btn,
.submit-btn {
  flex: 1;
  padding: 14px 20px;
  border: none;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}

.cancel-btn {
  background: var(--tg-theme-bg-color, #f0f0f0);
  color: var(--tg-theme-text-color, #000000);
}

.cancel-btn:hover {
  background: var(--tg-theme-hint-color, #e0e0e0);
}

.submit-btn {
  background: var(--tg-theme-button-color, #3390ec);
  color: var(--tg-theme-button-text-color, #ffffff);
}

.submit-btn:hover:not(:disabled) {
  opacity: 0.9;
}

.submit-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>

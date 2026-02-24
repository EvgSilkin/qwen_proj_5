<template>
  <div :class="['todo-item', { completed: task.completed }]">
    <!-- Чекбокс -->
    <label class="checkbox-wrapper">
      <input
        type="checkbox"
        :checked="task.completed"
        @change="$emit('toggle', task)"
      />
      <span class="checkbox"></span>
    </label>

    <!-- Текст задачи -->
    <div class="task-content">
      <span class="task-title">{{ task.title }}</span>
      <span class="task-date">{{ formatDate(task.created_at) }}</span>
    </div>

    <!-- Кнопки действий -->
    <div class="actions">
      <button class="action-btn edit" @click="$emit('edit', task)" title="Редактировать">
        ✏️
      </button>
      <button class="action-btn delete" @click="$emit('delete', task)" title="Удалить">
        🗑️
      </button>
    </div>
  </div>
</template>

<script setup>
defineProps({
  task: {
    type: Object,
    required: true
  }
})

defineEmits(['toggle', 'edit', 'delete'])

function formatDate(dateString) {
  const date = new Date(dateString)
  return date.toLocaleDateString('ru-RU', {
    day: 'numeric',
    month: 'short'
  })
}
</script>

<style scoped>
.todo-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background: var(--tg-theme-bg-color, #ffffff);
  border-radius: 12px;
  margin-bottom: 8px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: all 0.2s;
}

.todo-item:hover {
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
}

.todo-item.completed .task-title {
  text-decoration: line-through;
  color: var(--tg-theme-hint-color, #999999);
}

/* Чекбокс */
.checkbox-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  cursor: pointer;
  flex-shrink: 0;
}

.checkbox-wrapper input {
  position: absolute;
  opacity: 0;
  cursor: pointer;
}

.checkbox {
  width: 22px;
  height: 22px;
  border: 2px solid var(--tg-theme-button-color, #3390ec);
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.checkbox-wrapper input:checked + .checkbox {
  background: var(--tg-theme-button-color, #3390ec);
}

.checkbox-wrapper input:checked + .checkbox::after {
  content: '✓';
  color: var(--tg-theme-button-text-color, #ffffff);
  font-size: 14px;
  font-weight: bold;
}

/* Контент задачи */
.task-content {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.task-title {
  font-size: 15px;
  color: var(--tg-theme-text-color, #000000);
  word-wrap: break-word;
}

.task-date {
  font-size: 12px;
  color: var(--tg-theme-hint-color, #999999);
}

/* Кнопки действий */
.actions {
  display: flex;
  gap: 8px;
  flex-shrink: 0;
}

.action-btn {
  width: 32px;
  height: 32px;
  border: none;
  border-radius: 8px;
  background: transparent;
  cursor: pointer;
  font-size: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.2s;
}

.action-btn.edit:hover {
  background: rgba(51, 144, 236, 0.1);
}

.action-btn.delete:hover {
  background: rgba(255, 59, 48, 0.1);
}
</style>

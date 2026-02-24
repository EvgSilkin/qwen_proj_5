<template>
  <div class="todo-list">
    <!-- Заголовок -->
    <header class="header">
      <h1>Мои задачи</h1>
      <p class="subtitle" v-if="tasksStore.totalCount > 0">
        Всего: {{ tasksStore.totalCount }} | Выполнено: {{ tasksStore.completedCount }}
      </p>
    </header>

    <!-- Фильтры -->
    <div class="filters" v-if="tasksStore.totalCount > 0">
      <button
        v-for="filter in filters"
        :key="filter.value"
        :class="['filter-btn', { active: tasksStore.filter === filter.value }]"
        @click="tasksStore.setFilter(filter.value)"
      >
        {{ filter.label }}
      </button>
    </div>

    <!-- Список задач -->
    <div class="tasks-container">
      <div v-if="tasksStore.isLoading" class="loading">
        <LoadingSpinner message="Загрузка задач..." />
      </div>

      <div v-else-if="tasksStore.filteredTasks.length === 0" class="empty">
        <p>📭 Список задач пуст</p>
        <p v-if="tasksStore.filter !== 'all'" class="hint">
          Попробуйте выбрать другой фильтр
        </p>
      </div>

      <transition-group name="list" tag="div" class="tasks-wrapper">
        <TodoItem
          v-for="task in tasksStore.filteredTasks"
          :key="task.id"
          :task="task"
          @toggle="handleToggle"
          @edit="handleEdit"
          @delete="handleDelete"
        />
      </transition-group>
    </div>

    <!-- Кнопка добавления -->
    <button class="add-button" @click="showAddForm = true">
      ➕ Добавить задачу
    </button>

    <!-- Форма добавления/редактирования -->
    <AddTodoForm
      v-if="showAddForm"
      :edit-task="editingTask"
      @submit="handleSubmit"
      @cancel="showAddForm = false; editingTask = null"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useTasksStore } from '../stores/tasks'
import { useTelegram } from '../composables/useTelegram'
import TodoItem from './TodoItem.vue'
import AddTodoForm from './AddTodoForm.vue'
import LoadingSpinner from './LoadingSpinner.vue'

const props = defineProps({
  user: {
    type: Object,
    default: null
  }
})

const tasksStore = useTasksStore()
const { showConfirm } = useTelegram()

const showAddForm = ref(false)
const editingTask = ref(null)

const filters = [
  { value: 'all', label: 'Все' },
  { value: 'active', label: 'Активные' },
  { value: 'completed', label: 'Выполненные' }
]

onMounted(() => {
  tasksStore.fetchTasks()
})

async function handleToggle(task) {
  await tasksStore.toggleTask(task.id, !task.completed)
}

async function handleEdit(task) {
  editingTask.value = task
  showAddForm.value = true
}

async function handleDelete(task) {
  const confirmed = await showConfirm(`Удалить задачу "${task.title}"?`)
  if (confirmed) {
    await tasksStore.deleteTask(task.id)
  }
}

async function handleSubmit(title) {
  if (editingTask.value) {
    // Редактирование
    await tasksStore.updateTask(editingTask.value.id, { title })
  } else {
    // Создание
    await tasksStore.createTask(title)
  }
  
  showAddForm.value = false
  editingTask.value = null
}
</script>

<style scoped>
.todo-list {
  max-width: 600px;
  margin: 0 auto;
  padding-bottom: 80px;
}

.header {
  text-align: center;
  margin-bottom: 20px;
}

.header h1 {
  font-size: 24px;
  font-weight: 600;
  color: var(--tg-theme-text-color, #000000);
  margin-bottom: 8px;
}

.subtitle {
  font-size: 14px;
  color: var(--tg-theme-hint-color, #999999);
}

.filters {
  display: flex;
  gap: 8px;
  margin-bottom: 16px;
  padding: 8px;
  background: var(--tg-theme-bg-color, #ffffff);
  border-radius: 12px;
}

.filter-btn {
  flex: 1;
  padding: 8px 12px;
  border: none;
  border-radius: 8px;
  background: var(--tg-theme-bg-color, #f0f0f0);
  color: var(--tg-theme-text-color, #000000);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
}

.filter-btn.active {
  background: var(--tg-theme-button-color, #3390ec);
  color: var(--tg-theme-button-text-color, #ffffff);
}

.filter-btn:hover:not(.active) {
  background: var(--tg-theme-hint-color, #e0e0e0);
}

.tasks-container {
  min-height: 200px;
}

.loading {
  display: flex;
  justify-content: center;
  padding: 40px;
}

.empty {
  text-align: center;
  padding: 40px 20px;
  color: var(--tg-theme-hint-color, #999999);
}

.empty p {
  margin-bottom: 8px;
}

.empty .hint {
  font-size: 13px;
}

.add-button {
  position: fixed;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  width: calc(100% - 32px);
  max-width: 568px;
  padding: 14px 24px;
  border: none;
  border-radius: 12px;
  background: var(--tg-theme-button-color, #3390ec);
  color: var(--tg-theme-button-text-color, #ffffff);
  font-size: 16px;
  font-weight: 500;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(51, 144, 236, 0.3);
  transition: transform 0.2s, box-shadow 0.2s;
}

.add-button:active {
  transform: translateX(-50%) scale(0.98);
}

/* Анимации списка */
.list-enter-active,
.list-leave-active {
  transition: all 0.3s ease;
}

.list-enter-from {
  opacity: 0;
  transform: translateX(-30px);
}

.list-leave-to {
  opacity: 0;
  transform: translateX(30px);
}
</style>

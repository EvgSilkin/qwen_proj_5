/**
 * Tasks store для управления задачами.
 */
import { defineStore } from 'pinia'
import axios from 'axios'

const API_URL = 'http://localhost:8000'

export const useTasksStore = defineStore('tasks', {
  state: () => ({
    tasks: [],
    isLoading: false,
    error: null,
    filter: 'all' // 'all', 'active', 'completed'
  }),

  getters: {
    /**
     * Отфильтрованный список задач.
     */
    filteredTasks: (state) => {
      switch (state.filter) {
        case 'active':
          return state.tasks.filter(task => !task.completed)
        case 'completed':
          return state.tasks.filter(task => task.completed)
        default:
          return state.tasks
      }
    },

    /**
     * Общее количество задач.
     */
    totalCount: (state) => state.tasks.length,

    /**
     * Количество выполненных задач.
     */
    completedCount: (state) => state.tasks.filter(task => task.completed).length,

    /**
     * Статистика задач.
     */
    stats: (state) => ({
      total: state.tasks.length,
      completed: state.tasks.filter(task => task.completed).length,
      active: state.tasks.filter(task => !task.completed).length
    })
  },

  actions: {
    /**
     * Загрузка списка задач.
     */
    async fetchTasks() {
      this.isLoading = true
      this.error = null

      try {
        const response = await axios.get(`${API_URL}/api/tasks`)
        this.tasks = response.data
      } catch (error) {
        this.error = error.response?.data?.detail || 'Ошибка загрузки задач'
        console.error('Fetch tasks error:', error)
        throw error
      } finally {
        this.isLoading = false
      }
    },

    /**
     * Создание новой задачи.
     */
    async createTask(title) {
      try {
        const response = await axios.post(`${API_URL}/api/tasks`, { title })
        
        // Оптимистичное добавление в список
        this.tasks.push(response.data)
        
        return response.data
      } catch (error) {
        this.error = error.response?.data?.detail || 'Ошибка создания задачи'
        console.error('Create task error:', error)
        throw error
      }
    },

    /**
     * Обновление задачи.
     */
    async updateTask(taskId, updates) {
      // Оптимистичное обновление
      const taskIndex = this.tasks.findIndex(t => t.id === taskId)
      if (taskIndex === -1) return

      const previousTask = { ...this.tasks[taskIndex] }
      this.tasks[taskIndex] = { ...this.tasks[taskIndex], ...updates }

      try {
        const response = await axios.put(`${API_URL}/api/tasks/${taskId}`, updates)
        this.tasks[taskIndex] = response.data
        return response.data
      } catch (error) {
        // Откат изменений при ошибке
        this.tasks[taskIndex] = previousTask
        this.error = error.response?.data?.detail || 'Ошибка обновления задачи'
        console.error('Update task error:', error)
        throw error
      }
    },

    /**
     * Удаление задачи.
     */
    async deleteTask(taskId) {
      const taskIndex = this.tasks.findIndex(t => t.id === taskId)
      if (taskIndex === -1) return

      const removedTask = this.tasks[taskIndex]
      
      // Оптимистичное удаление
      this.tasks.splice(taskIndex, 1)

      try {
        await axios.delete(`${API_URL}/api/tasks/${taskId}`)
      } catch (error) {
        // Откат при ошибке
        this.tasks.splice(taskIndex, 0, removedTask)
        this.error = error.response?.data?.detail || 'Ошибка удаления задачи'
        console.error('Delete task error:', error)
        throw error
      }
    },

    /**
     * Переключение статуса выполнения задачи.
     */
    async toggleTask(taskId, completed) {
      return this.updateTask(taskId, { completed })
    },

    /**
     * Установка фильтра.
     */
    setFilter(filter) {
      this.filter = filter
    }
  }
})

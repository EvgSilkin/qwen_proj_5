/**
 * Auth store для управления аутентификацией.
 */
import { defineStore } from 'pinia'
import axios from 'axios'

const API_URL = 'http://localhost:8000'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('todo_token') || null,
    isLoading: false,
    error: null
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
    userName: (state) => state.user?.first_name || 'User'
  },

  actions: {
    /**
     * Верификация Telegram initData и получение токена.
     */
    async verifyTelegram(initData) {
      this.isLoading = true
      this.error = null

      try {
        const response = await axios.post(`${API_URL}/api/auth/verify`, {
          initData
        })

        this.token = response.data.access_token
        this.user = response.data.user

        // Сохраняем токен в localStorage
        localStorage.setItem('todo_token', this.token)

        // Настраиваем axios interceptor для всех запросов
        this.setupAxiosInterceptor()

        return response.data
      } catch (error) {
        this.error = error.response?.data?.detail || 'Ошибка аутентификации'
        console.error('Auth error:', error)
        throw error
      } finally {
        this.isLoading = false
      }
    },

    /**
     * Выход из системы.
     */
    logout() {
      this.token = null
      this.user = null
      localStorage.removeItem('todo_token')
    },

    /**
     * Настройка axios interceptor для автоматического добавления токена.
     */
    setupAxiosInterceptor() {
      axios.interceptors.request.use((config) => {
        if (this.token) {
          config.headers.Authorization = `Bearer ${this.token}`
        }
        return config
      })
    }
  }
})

<template>
  <div class="app" :style="themeStyles">
    <LoadingSpinner v-if="authStore.isLoading && !authStore.user" />
    
    <template v-else>
      <TodoList 
        v-if="authStore.isAuthenticated"
        :user="authStore.user"
      />
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from './stores/auth'
import { useTelegram } from './composables/useTelegram'
import TodoList from './components/TodoList.vue'
import LoadingSpinner from './components/LoadingSpinner.vue'

const authStore = useAuthStore()
const { initData, isReady, setupTheme } = useTelegram()

// Стили темы из Telegram
const themeStyles = computed(() => ({
  '--tg-bg': 'var(--tg-theme-bg-color, #ffffff)',
  '--tg-text': 'var(--tg-theme-text-color, #000000)',
  '--tg-button': 'var(--tg-theme-button-color, #3390ec)',
  '--tg-button-text': 'var(--tg-theme-button-text-color, #ffffff)',
  '--tg-hint': 'var(--tg-theme-hint-color, #999999)'
}))

onMounted(async () => {
  // Настраиваем тему
  setupTheme()
  
  // Ждем готовности Telegram
  if (isReady.value && initData.value) {
    try {
      await authStore.verifyTelegram(initData.value)
    } catch (error) {
      console.error('Failed to authenticate:', error)
    }
  }
})
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  background-color: var(--tg-theme-bg-color, #f5f5f5);
  color: var(--tg-theme-text-color, #000000);
  min-height: 100vh;
}

.app {
  min-height: 100vh;
  padding: 16px;
  background-color: var(--tg-theme-bg-color, #f5f5f5);
}
</style>

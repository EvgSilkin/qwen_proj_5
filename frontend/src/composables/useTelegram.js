/**
 * Telegram WebApp composable.
 * Предоставляет доступ к API Telegram WebApp.
 */
import { ref, onMounted } from 'vue'

export function useTelegram() {
  const tg = ref(null)
  const user = ref(null)
  const initData = ref('')
  const isReady = ref(false)

  onMounted(() => {
    // Получаем объект Telegram WebApp
    if (window.Telegram && window.Telegram.WebApp) {
      tg.value = window.Telegram.WebApp
      
      // Готовность WebApp
      tg.value.ready()
      
      // Разворачиваем на весь экран
      tg.value.expand()
      
      // Получаем данные пользователя
      user.value = tg.value.initDataUnsafe?.user || null
      
      // Получаем initData для верификации
      initData.value = tg.value.initData || ''
      
      isReady.value = true
      
      console.log('Telegram WebApp initialized:', {
        user: user.value,
        platform: tg.value.platform
      })
    } else {
      console.warn('Telegram WebApp not available (running outside Telegram)')
      // Для тестирования вне Telegram
      isReady.value = true
    }
  })

  /**
   * Показать подтверждение действия
   */
  function showConfirm(message) {
    return new Promise((resolve) => {
      if (tg.value) {
        tg.value.showConfirm(message, resolve)
      } else {
        resolve(window.confirm(message))
      }
    })
  }

  /**
   * Показать уведомление
   */
  function showAlert(message) {
    if (tg.value) {
      tg.value.showAlert(message)
    } else {
      alert(message)
    }
  }

  /**
   * Закрыть Mini App
   */
  function closeApp() {
    if (tg.value) {
      tg.value.close()
    }
  }

  /**
   * Установить цвета темы
   */
  function setupTheme() {
    if (tg.value) {
      const params = tg.value.themeParams
      
      // Устанавливаем CSS переменные для темы
      document.documentElement.style.setProperty('--tg-theme-bg-color', params.bg_color || '#ffffff')
      document.documentElement.style.setProperty('--tg-theme-text-color', params.text_color || '#000000')
      document.documentElement.style.setProperty('--tg-theme-button-color', params.button_color || '#3390ec')
      document.documentElement.style.setProperty('--tg-theme-button-text-color', params.button_text_color || '#ffffff')
      document.documentElement.style.setProperty('--tg-theme-hint-color', params.hint_color || '#999999')
      document.documentElement.style.setProperty('--tg-theme-link-color', params.link_color || '#3390ec')
    }
  }

  return {
    tg,
    user,
    initData,
    isReady,
    showConfirm,
    showAlert,
    closeApp,
    setupTheme
  }
}

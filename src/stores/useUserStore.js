import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useUserStore = defineStore('user', () => {
  const user = ref(null) // Auth user + Firestore data
  const isLoading = ref(true)
  const stats = ref({
    totalQuizzes: 0,
    criticalTopics: []
  })

  const setUser = (userData) => {
    user.value = userData
  }

  const clearUser = () => {
    user.value = null
    stats.value = { totalQuizzes: 0, criticalTopics: [] }
  }

  const setLoading = (status) => {
    isLoading.value = status
  }

  const fetchStats = async (uid) => {
    // In un caso reale faremmo una query su users/{uid}/quiz_results
    // Per ora facciamo un mock per mostrare la gamification
    stats.value.totalQuizzes = 12
    stats.value.criticalTopics = ["Limiti di velocità", "Limiti di velocità", "Precedenza"]
  }

  const rank = computed(() => {
    const q = stats.value.totalQuizzes
    if (q === 0) return "Novellino"
    if (q <= 5) return "Principiante"
    if (q <= 20) return "Allievo Volenteroso"
    if (q <= 50) return "Esperto della Teoria"
    return "Maestro del Codice"
  })

  const funnyTitle = computed(() => {
    const topics = stats.value.criticalTopics
    if (topics.length === 0) return "Aspirante Pilota"
    
    // Trova l'argomento peggiore (frequenza)
    const frequency = {}
    let worst = topics[0]
    let max = 0
    for(const t of topics) {
      frequency[t] = (frequency[t] || 0) + 1
      if (frequency[t] > max) {
        max = frequency[t]
        worst = t
      }
    }

    if (worst.includes("precedenza") || worst.includes("Precedenza")) return "L'acerrimo nemico degli STOP"
    if (worst.includes("velocità") || worst.includes("velocita")) return "Pilota da F1"
    if (worst.includes("Sosta")) return "Parcheggiatore abusivo"
    if (worst.includes("illuminazione")) return "Lucciola nel buio"
    
    return "Re degli errori sparsi"
  })

  const nextRankProgress = computed(() => {
    const q = stats.value.totalQuizzes
    if (q <= 5) return (q / 5) * 100
    if (q <= 20) return ((q - 5) / 15) * 100
    if (q <= 50) return ((q - 20) / 30) * 100
    return 100
  })

  return {
    user,
    isLoading,
    stats,
    setUser,
    clearUser,
    setLoading,
    fetchStats,
    rank,
    funnyTitle,
    nextRankProgress
  }
})

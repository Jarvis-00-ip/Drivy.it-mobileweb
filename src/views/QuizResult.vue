<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useQuizStore } from '../stores/useQuizStore'
import IconTrophy from '~icons/mdi/trophy'
import IconSad from '~icons/mdi/emoticon-sad'
import IconHome from '~icons/mdi/home'
import IconShare from '~icons/mdi/share-variant'
import IconCheckCircle from '~icons/mdi/check-circle'
import IconCancel from '~icons/mdi/close-circle'

const router = useRouter()
const route = useRoute()
const quizStore = useQuizStore()

const score = parseInt(route.query.score || 0)
const total = parseInt(route.query.total || 40)
const mode = route.query.mode || 'simulation'
const errors = total - score

const percentage = total > 0 ? Math.round((score / total) * 100) : 0
const isSimulation = total === 40 && mode === 'simulation'
const passed = isSimulation && errors <= 3
const failed = isSimulation && errors > 3

const resultColorClass = computed(() => {
  if (passed) return 'text-success'
  if (failed) return 'text-error'
  if (percentage >= 90) return 'text-success'
  if (percentage >= 60) return 'text-primary'
  return 'text-error'
})

const resultBgClass = computed(() => {
  if (passed) return 'bg-success/15'
  if (failed) return 'bg-error/15'
  if (percentage >= 90) return 'bg-success/15'
  if (percentage >= 60) return 'bg-primary/15'
  return 'bg-error/15'
})

const shareResult = () => {
  const text = isSimulation 
    ? `${passed ? 'PROMOSSO ✅' : 'BOCCIATO ❌'} Ho totalizzato ${score} su ${total} nel simulatore patente DRIVY.IT! 🚗 Mettiti alla prova anche tu!`
    : `Ho totalizzato ${score} su ${total} nel simulatore patente DRIVY.IT! 🚗 Mettiti alla prova anche tu!`
  
  if (navigator.share) {
    navigator.share({
      title: 'Risultato Quiz',
      text: text
    }).catch(console.error)
  } else {
    alert(text)
  }
}

const mockAnswers = [
  { id: 1, text: "Il limite di velocità sulle strade extraurbane principali è di 110 km/h.", userAnswer: true, isCorrect: true, correctAnswer: true },
  { id: 2, text: "In presenza del segnale di STOP è obbligatorio fermarsi solo se ci sono veicoli in arrivo.", userAnswer: true, isCorrect: false, correctAnswer: false },
  { id: 3, text: "La patente B consente di guidare motocicli fino a 125 cc (solo in Italia).", userAnswer: false, isCorrect: false, correctAnswer: true }
]

const answers = quizStore.quizLog.length > 0 ? quizStore.quizLog : mockAnswers
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background-dark text-text-primary">
    <!-- TopBar finta -->
    <header class="w-full max-w-md mx-auto bg-background-dark px-4 py-3 flex items-center shadow-sm z-10 sticky top-0 border-b border-surface-elevated">
      <h1 class="text-white font-extrabold text-lg">Risultato</h1>
    </header>

    <main class="flex-1 w-full max-w-md mx-auto overflow-y-auto p-4 pb-32">
      <!-- Card Risultato -->
      <div class="w-full bg-surface-elevated rounded-3xl p-6 flex flex-col items-center shadow-lg mb-6">
        <div class="w-20 h-20 rounded-full flex items-center justify-center mb-4" :class="resultBgClass">
          <IconTrophy v-if="passed" class="text-4xl" :class="resultColorClass" />
          <IconSad v-else-if="failed" class="text-4xl" :class="resultColorClass" />
          <IconTrophy v-else class="text-4xl" :class="resultColorClass" />
        </div>

        <div v-if="isSimulation" class="px-4 py-1.5 rounded-full mb-3" :class="resultBgClass">
          <span class="font-extrabold text-sm tracking-wider" :class="resultColorClass">
            {{ passed ? '✅ PROMOSSO' : '❌ BOCCIATO' }}
          </span>
        </div>

        <h2 class="text-6xl font-extrabold leading-none mb-1" :class="resultColorClass">{{ score }} / {{ total }}</h2>
        <p class="text-text-secondary text-sm mb-6">{{ percentage }}% di risposte corrette</p>

        <div class="flex w-full justify-evenly">
          <div class="flex flex-col items-center">
            <span class="text-3xl font-extrabold text-success">{{ score }}</span>
            <span class="text-xs text-text-secondary">Corrette</span>
          </div>
          <div class="flex flex-col items-center">
            <span class="text-3xl font-extrabold text-error">{{ errors }}</span>
            <span class="text-xs text-text-secondary">Errori</span>
          </div>
          <div class="flex flex-col items-center">
            <span class="text-3xl font-extrabold text-text-secondary">{{ total }}</span>
            <span class="text-xs text-text-secondary">Totale</span>
          </div>
        </div>

        <p v-if="isSimulation" class="mt-4 text-[13px] text-center" :class="resultColorClass">
          {{ failed ? 'Troppi errori — massimo 3 consentiti' : 'Ottimo! Meno di 4 errori' }}
        </p>
      </div>

      <h3 class="text-white text-lg font-bold mb-3">Riepilogo Domande</h3>

      <!-- Lista Risposte -->
      <div class="flex flex-col gap-3">
        <div 
          v-for="ans in answers" 
          :key="ans.id"
          class="w-full rounded-2xl p-4 flex gap-3 border"
          :class="ans.isCorrect ? 'bg-success/10 border-success/30' : 'bg-error/10 border-error/30'"
        >
          <IconCheckCircle v-if="ans.isCorrect" class="text-success text-2xl shrink-0 mt-0.5" />
          <IconCancel v-else class="text-error text-2xl shrink-0 mt-0.5" />
          <div class="flex-1">
            <p class="text-white text-sm leading-tight mb-2">{{ ans.text || ans.question }}</p>
            <div class="flex justify-between items-center w-full">
              <span class="text-[13px] font-semibold" :class="ans.isCorrect ? 'text-text-secondary' : 'text-error'">
                Tua: {{ ans.userAnswer ? 'Vero' : 'Falso' }}
              </span>
              <span v-if="!ans.isCorrect" class="text-[13px] font-bold text-success">
                Corretta: {{ ans.correctAnswer ? 'Vero' : 'Falso' }}
              </span>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- Bottom Actions -->
    <div class="fixed bottom-0 w-full max-w-md mx-auto bg-surface border-t border-surface-elevated p-4 pb-safe-bottom z-50">
      <button @click="router.push('/')" class="w-full bg-primary text-background-dark font-bold py-3.5 rounded-xl flex justify-center items-center gap-2 mb-3 active:scale-95 transition-transform">
        <IconHome class="text-xl" />
        Torna alla Dashboard
      </button>
      <button @click="shareResult" class="w-full bg-surface-elevated text-white font-bold py-3.5 rounded-xl flex justify-center items-center gap-2 active:scale-95 transition-transform">
        <IconShare class="text-xl" />
        Condividi Risultato
      </button>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, computed, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useQuizStore } from '../stores/useQuizStore'
import IconCheck from '~icons/mdi/check-circle'
import IconCancel from '~icons/mdi/cancel'
import IconTimer from '~icons/mdi/timer-outline'
import IconBack from '~icons/mdi/arrow-left'

const router = useRouter()
const route = useRoute()
const quizStore = useQuizStore()

const quizType = route.query.type || 'simulation'

onMounted(() => {
  quizStore.loadMockQuestions()
  quizStore.startTimer()
})

onUnmounted(() => {
  quizStore.stopTimer()
})

watch(() => quizStore.isFinished, (finished) => {
  if (finished) {
    const score = quizStore.questions.length - quizStore.totalErrors
    router.push({
      path: '/quiz-result',
      query: {
        score: score,
        total: quizStore.questions.length,
        mode: quizType
      }
    })
  }
})

const currentQuestion = computed(() => quizStore.questions[quizStore.currentIndex])

const formattedTimer = computed(() => {
  const m = Math.floor(quizStore.timeLeftSeconds / 60)
  const s = quizStore.timeLeftSeconds % 60
  return `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`
})

const handleAnswer = (answer) => {
  quizStore.answerQuestion(answer)
}

const handleClose = () => {
  quizStore.stopTimer()
  router.push('/')
}
</script>

<template>
  <div class="flex flex-col h-screen bg-background-dark text-text-primary pt-safe-top pb-safe-bottom">
    <!-- Header -->
    <div class="flex items-center justify-between p-4 border-b border-surface-elevated bg-surface">
      <button @click="handleClose" class="p-2">
        <IconBack class="text-2xl" />
      </button>
      <div class="font-bold text-lg tracking-widest text-primary">DRIVY.IT</div>
      <div class="flex items-center text-primary font-bold">
        <IconTimer class="mr-1 text-xl" />
        {{ formattedTimer }}
      </div>
    </div>

    <!-- Quiz Session -->
    <div v-if="!quizStore.isFinished && currentQuestion" class="flex-1 flex flex-col p-6 overflow-y-auto">
      <!-- Progress -->
      <div class="flex justify-between items-end mb-2">
        <span class="text-sm font-bold text-text-secondary tracking-widest uppercase">Domanda</span>
        <span class="text-xl font-bold">{{ quizStore.currentIndex + 1 }} / {{ quizStore.questions.length }}</span>
      </div>
      <div class="w-full h-2 bg-surface-elevated rounded-full mb-8 overflow-hidden">
        <div 
          class="h-full bg-primary transition-all duration-300"
          :style="{ width: `${((quizStore.currentIndex) / quizStore.questions.length) * 100}%` }"
        ></div>
      </div>

      <!-- Card Domanda -->
      <div class="flex-1 flex flex-col justify-center items-center bg-surface rounded-[20px] p-6 shadow-lg mb-8">
        <h2 class="text-2xl sm:text-3xl font-extrabold text-center leading-snug">
          {{ currentQuestion.question }}
        </h2>
      </div>

      <!-- Azioni -->
      <div class="flex gap-4">
        <button 
          @click="handleAnswer(true)"
          class="flex-1 flex justify-center items-center gap-2 bg-primary text-background-dark py-5 rounded-full font-extrabold text-xl shadow-md active:scale-95 transition-transform"
        >
          <IconCheck class="text-2xl" />
          VERO
        </button>
        <button 
          @click="handleAnswer(false)"
          class="flex-1 flex justify-center items-center gap-2 bg-[#BA1A1A] text-white py-5 rounded-full font-extrabold text-xl shadow-md active:scale-95 transition-transform"
        >
          <IconCancel class="text-2xl" />
          FALSO
        </button>
      </div>
    </div>

    <!-- Il quiz viene reindirizzato a /quiz-result in automatico -->
  </div>
</template>

import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { auth, db } from '../firebase'
import { collection, addDoc, serverTimestamp } from 'firebase/firestore'

export const useQuizStore = defineStore('quiz', () => {
  const questions = ref([])
  const currentIndex = ref(0)
  const answers = ref([])
  const isTimeUp = ref(false)
  const isFinished = ref(false)
  const totalSeconds = ref(20 * 60) // 20 minuti
  const timeLeftSeconds = ref(20 * 60)
  let timerInterval = null

  const loadMockQuestions = () => {
    questions.value = [
      { id: 'q1', question: 'Il segnale raffigurato vieta il transito a tutti i veicoli.', answer: false, figure: 'segnale_divieto' },
      { id: 'q2', question: 'La distanza di sicurezza deve essere mantenuta per evitare tamponamenti.', answer: true, figure: null },
      { id: 'q3', question: 'In presenza del segnale raffigurato è consentito il sorpasso.', answer: false, figure: 'segnale_sorpasso' },
      { id: 'q4', question: 'I dispositivi di illuminazione vanno usati da mezz\'ora dopo il tramonto.', answer: true, figure: null },
    ]
    resetQuiz()
  }

  const resetQuiz = () => {
    currentIndex.value = 0
    answers.value = []
    isTimeUp.value = false
    isFinished.value = false
    timeLeftSeconds.value = totalSeconds.value
    stopTimer()
  }

  const startTimer = () => {
    if (timerInterval) clearInterval(timerInterval)
    timerInterval = setInterval(() => {
      if (timeLeftSeconds.value > 0) {
        timeLeftSeconds.value--
      } else {
        stopTimer()
        isTimeUp.value = true
        submitQuiz()
      }
    }, 1000)
  }

  const stopTimer = () => {
    if (timerInterval) {
      clearInterval(timerInterval)
      timerInterval = null
    }
  }

  const answerQuestion = (userAnswer) => {
    const q = questions.value[currentIndex.value]
    const isCorrect = q.answer === userAnswer
    answers.value.push({
      questionId: q.id,
      userAnswer,
      isCorrect,
      topic: q.question // Mock topic
    })

    if (currentIndex.value < questions.value.length - 1) {
      currentIndex.value++
    } else {
      submitQuiz()
    }
  }

  const totalErrors = computed(() => {
    return answers.value.filter(a => !a.isCorrect).length
  })

  const passed = computed(() => {
    // Es. massimo 4 errori per passare su 40 (qui in mock 1 errore massimo)
    return totalErrors.value <= 1
  })

  const submitQuiz = async () => {
    stopTimer()
    isFinished.value = true

    const user = auth.currentUser
    if (!user) return

    const criticalTopics = answers.value
      .filter(a => !a.isCorrect)
      .map(a => a.topic)

    try {
      await addDoc(collection(db, `users/${user.uid}/quiz_results`), {
        date: serverTimestamp(),
        quiz_type: "Scheda Ministeriale",
        total_errors: totalErrors.value,
        passed: passed.value,
        critical_topics: criticalTopics
      })
    } catch (e) {
      console.error("Errore salvataggio quiz", e)
    }
  }

  return {
    questions,
    currentIndex,
    answers,
    isTimeUp,
    isFinished,
    totalSeconds,
    timeLeftSeconds,
    loadMockQuestions,
    resetQuiz,
    startTimer,
    stopTimer,
    answerQuestion,
    submitQuiz,
    totalErrors,
    passed
  }
})

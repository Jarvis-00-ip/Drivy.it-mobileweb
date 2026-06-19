<script setup>
import { useRouter } from 'vue-router'
import IconAssignment from '~icons/mdi/assignment'
import IconPlay from '~icons/mdi/play'
import IconError from '~icons/mdi/alert-circle-outline'
import IconChevronRight from '~icons/mdi/chevron-right'

const router = useRouter()

const startSimulation = () => {
  router.push('/quiz-session?type=simulation')
}

const reviewErrors = () => {
  router.push('/error-review')
}
</script>

<template>
  <div class="w-full flex flex-col p-6 gap-6">
    <h2 class="text-3xl font-extrabold text-white mb-2">Esame</h2>

    <!-- Card Simulazione Esame Principale -->
    <div 
      @click="startSimulation"
      class="w-full bg-primary rounded-3xl p-8 shadow-[0_4px_20px_rgba(204,255,0,0.3)] cursor-pointer active:scale-95 transition-transform flex flex-col items-center"
    >
      <IconAssignment class="text-background-dark text-6xl mb-4" />
      <h3 class="text-2xl font-extrabold text-background-dark tracking-wider mb-2 text-center">SIMULAZIONE ESAME</h3>
      <p class="text-background-dark/80 text-sm text-center mb-6">40 domande · 20 minuti · max 3 errori</p>
      
      <button class="w-full bg-background-dark text-primary font-extrabold py-4 rounded-full flex justify-center items-center gap-2">
        <IconPlay class="text-xl" />
        AVVIA SUBITO
      </button>
    </div>

    <!-- Card Revisione Errori -->
    <div 
      @click="reviewErrors"
      class="w-full bg-surface-elevated rounded-2xl p-5 cursor-pointer active:scale-95 transition-transform flex items-center shadow-lg"
    >
      <div class="w-12 h-12 rounded-xl bg-error/15 flex items-center justify-center shrink-0">
        <IconError class="text-error text-2xl" />
      </div>
      <div class="ml-4 flex-1">
        <h4 class="font-bold text-white text-base">Rivedi i tuoi Errori</h4>
        <p class="text-text-secondary text-[13px] leading-tight mt-1">Allena le domande che hai sbagliato in passato</p>
      </div>
      <IconChevronRight class="text-text-secondary text-2xl" />
    </div>
  </div>
</template>

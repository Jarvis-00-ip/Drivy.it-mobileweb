<script setup>
import { useRouter } from 'vue-router'
import IconBack from '~icons/mdi/arrow-left'
import IconPlay from '~icons/mdi/play'
import IconError from '~icons/mdi/alert-circle-outline'

const router = useRouter()

const mockErrors = [
  { id: 1, text: "Il limite di velocità sulle strade extraurbane principali è di 110 km/h.", topic: "Limiti di Velocità" },
  { id: 2, text: "La patente B consente di guidare motocicli fino a 125 cc (solo in Italia).", topic: "Documenti di Guida" }
]

const startErrorQuiz = () => {
  router.push('/quiz-session?type=errors')
}
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background-dark text-text-primary">
    <!-- TopBar -->
    <header class="w-full max-w-md mx-auto bg-background-dark px-4 py-3 flex items-center shadow-sm z-10 sticky top-0 border-b border-surface-elevated">
      <IconBack @click="router.back()" class="text-white text-2xl mr-3 cursor-pointer" />
      <h1 class="text-white font-extrabold text-lg">Revisione Errori</h1>
    </header>

    <main class="flex-1 w-full max-w-md mx-auto p-6">
      <div class="bg-error/15 rounded-3xl p-6 flex flex-col items-center mb-8 border border-error/30 text-center">
        <IconError class="text-error text-5xl mb-3" />
        <h2 class="text-white font-bold text-xl mb-1">Hai {{ mockErrors.length }} errori da recuperare</h2>
        <p class="text-error text-sm mb-6">Allenati specificatamente sulle domande che hai sbagliato in passato per non ripetere lo stesso errore all'esame.</p>
        
        <button 
          @click="startErrorQuiz"
          class="w-full bg-error text-white font-bold py-3.5 rounded-xl flex justify-center items-center gap-2 active:scale-95 transition-transform"
        >
          <IconPlay class="text-xl" />
          Avvia Quiz Errori
        </button>
      </div>

      <h3 class="text-white text-lg font-bold mb-4">I tuoi errori più recenti</h3>
      
      <div class="flex flex-col gap-3">
        <div 
          v-for="err in mockErrors" 
          :key="err.id"
          class="bg-surface-elevated p-4 rounded-xl"
        >
          <span class="text-[11px] font-bold text-error uppercase tracking-wider mb-1 block">{{ err.topic }}</span>
          <p class="text-white text-sm leading-tight">{{ err.text }}</p>
        </div>
      </div>
    </main>
  </div>
</template>

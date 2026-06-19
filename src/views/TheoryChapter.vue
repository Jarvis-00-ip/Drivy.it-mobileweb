<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import IconBack from '~icons/mdi/arrow-left'
import IconCheck from '~icons/mdi/check'

const router = useRouter()
const route = useRoute()

const chapterId = route.params.id

// Mock chapter data
const chapter = ref({
  id: chapterId,
  title: 'Limiti di Velocità',
  body: `
    <h3>I Limiti Generali</h3>
    <p>Il conducente deve sempre regolare la velocità in modo da non costituire pericolo per la sicurezza. I limiti massimi generali sono:</p>
    <ul>
      <li><strong>130 km/h</strong> sulle autostrade (110 km/h in caso di pioggia)</li>
      <li><strong>110 km/h</strong> sulle strade extraurbane principali (90 km/h in caso di pioggia)</li>
      <li><strong>90 km/h</strong> sulle strade extraurbane secondarie</li>
      <li><strong>50 km/h</strong> nei centri abitati</li>
    </ul>
    
    <h3>Limiti per i Neopatentati</h3>
    <p>Per i primi 3 anni dal conseguimento della patente B, non è consentito superare:</p>
    <ul>
      <li><strong>100 km/h</strong> in autostrada</li>
      <li><strong>90 km/h</strong> sulle strade extraurbane principali</li>
    </ul>

    <h3>Adeguamento della Velocità</h3>
    <p>La velocità deve essere particolarmente moderata:</p>
    <ul>
      <li>Nelle curve, nei tratti a visibilità limitata e in prossimità di intersezioni</li>
      <li>Vicino a scuole e luoghi frequentati da bambini</li>
      <li>In caso di nebbia, foschia o pioggia intensa</li>
    </ul>
  `
})

const markAsRead = () => {
  alert('Capitolo segnato come completato!')
  router.back()
}
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background-dark text-text-primary">
    <!-- TopBar fissa in alto che sfuma -->
    <header class="w-full max-w-md mx-auto bg-background-dark/90 backdrop-blur-sm px-4 py-3 flex items-center shadow-sm z-10 sticky top-0 border-b border-surface-elevated">
      <IconBack @click="router.back()" class="text-white text-2xl mr-3 cursor-pointer" />
      <h1 class="text-white font-extrabold text-lg truncate">{{ chapter.title }}</h1>
    </header>

    <main class="flex-1 w-full max-w-md mx-auto p-6 pb-32">
      <h2 class="text-3xl font-extrabold text-primary mb-6 leading-tight">{{ chapter.title }}</h2>
      
      <!-- Contenuto formattato -->
      <div class="prose prose-invert prose-p:text-text-secondary prose-p:leading-relaxed prose-h3:text-white prose-h3:mt-6 prose-h3:mb-2 prose-ul:text-text-secondary prose-li:my-1 max-w-none" v-html="chapter.body">
      </div>
    </main>

    <!-- Bottom Action -->
    <div class="fixed bottom-0 w-full max-w-md mx-auto bg-surface border-t border-surface-elevated p-4 pb-safe-bottom z-50">
      <button 
        @click="markAsRead"
        class="w-full bg-primary text-background-dark font-bold py-3.5 rounded-xl flex justify-center items-center gap-2 active:scale-95 transition-transform"
      >
        <IconCheck class="text-xl" />
        Segna come Letto
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import IconBack from '~icons/mdi/arrow-left'
import IconSend from '~icons/mdi/send'

const router = useRouter()

const postTitle = ref('')
const postBody = ref('')
const selectedGroup = ref('Aiuto Patente')

const groups = [
  { id: 'aiuto', name: 'Aiuto Patente', icon: '❓' },
  { id: 'motori', name: 'Motori & Auto', icon: '🏎️' },
  { id: 'esame', name: 'Esame di Pratica', icon: '🚦' },
  { id: 'teoria', name: 'Teoria e Quiz', icon: '📚' }
]

const submitPost = () => {
  if (postTitle.value.trim() === '' || postBody.value.trim() === '') return
  // mock invio
  alert('Post inviato con successo!')
  router.back()
}
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background-dark text-text-primary">
    <!-- TopBar -->
    <header class="w-full max-w-md mx-auto bg-background-dark px-4 py-3 flex items-center justify-between shadow-sm z-10 sticky top-0 border-b border-surface-elevated">
      <div class="flex items-center">
        <IconBack @click="router.back()" class="text-white text-2xl mr-3 cursor-pointer" />
        <h1 class="text-white font-extrabold text-lg">Nuovo Post</h1>
      </div>
      <button 
        @click="submitPost"
        class="bg-primary text-background-dark px-4 py-1.5 rounded-full font-bold text-sm disabled:opacity-50"
        :disabled="postTitle.trim() === '' || postBody.trim() === ''"
      >
        Pubblica
      </button>
    </header>

    <main class="flex-1 w-full max-w-md mx-auto p-4 flex flex-col gap-4">
      <div class="bg-surface-elevated rounded-2xl p-4">
        <label class="block text-text-secondary text-xs font-bold uppercase tracking-wider mb-2">Seleziona il Gruppo</label>
        <select 
          v-model="selectedGroup"
          class="w-full bg-background-dark border border-surface text-white text-sm rounded-xl px-3 py-3 outline-none focus:border-primary appearance-none"
        >
          <option v-for="g in groups" :key="g.id" :value="g.name">{{ g.icon }} {{ g.name }}</option>
        </select>
      </div>

      <div class="bg-surface-elevated rounded-2xl p-4 flex-1 flex flex-col">
        <input 
          v-model="postTitle"
          type="text" 
          placeholder="Un titolo accattivante..." 
          class="w-full bg-transparent text-white font-bold text-lg mb-3 outline-none placeholder:text-text-muted"
        />
        <div class="w-full h-[1px] bg-surface mb-3"></div>
        <textarea 
          v-model="postBody"
          placeholder="Scrivi qui il tuo messaggio alla community..." 
          class="w-full flex-1 bg-transparent text-text-secondary text-sm resize-none outline-none placeholder:text-text-muted leading-relaxed"
        ></textarea>
      </div>
    </main>
  </div>
</template>

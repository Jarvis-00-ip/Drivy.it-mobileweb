<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import IconBack from '~icons/mdi/arrow-left'
import IconUpvote from '~icons/mdi/arrow-up-bold'
import IconComment from '~icons/mdi/comment-text-outline'
import IconSend from '~icons/mdi/send'

const router = useRouter()
const route = useRoute()

const postId = route.params.id

// Mock data
const post = ref({
  id: postId,
  authorName: 'Marco',
  authorVehicle: 'Fiat Panda',
  groupName: 'Esame di Pratica',
  groupIcon: '🚦',
  title: 'Ho passato l\'esame pratico oggi! Ecco le domande che mi ha fatto l\'esaminatore.',
  body: 'Ragazzi finalmente ce l\'ho fatta! L\'esaminatore è stato abbastanza severo ma giusto. Mi ha fatto accostare a destra e mi ha chiesto di aprirgli il cofano per indicargli dove si controlla l\'olio motore e il liquido dei freni. Poi parcheggio a S al primo colpo e un po\' di extraurbana.',
  upvotes: 42,
  createdAt: '2 ore fa'
})

const comments = ref([
  { id: 1, authorName: 'Giulia99', authorVehicle: 'Lancia Ypsilon', text: 'Grande Marco! Complimenti 🎉 Ma ti ha fatto fare anche la retromarcia in curva?', createdAt: '1 ora fa' },
  { id: 2, authorName: 'Luca_RM', authorVehicle: 'Golf GTI', text: 'A me ha chiesto dove si mette il liquido lavavetri, e ho indicato l\'olio ahaha. Bocciato ovviamente.', createdAt: '45 min fa' }
])

const newComment = ref('')

const addComment = () => {
  if (newComment.value.trim() === '') return
  comments.value.push({
    id: Date.now(),
    authorName: 'Tu',
    authorVehicle: 'La tua auto',
    text: newComment.value,
    createdAt: 'Adesso'
  })
  newComment.value = ''
}
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background-dark text-text-primary pb-20">
    <header class="w-full max-w-md mx-auto bg-background-dark px-4 py-3 flex items-center shadow-sm z-10 sticky top-0 border-b border-surface-elevated">
      <IconBack @click="router.back()" class="text-white text-2xl mr-3 cursor-pointer" />
      <h1 class="text-white font-extrabold text-lg">Post</h1>
    </header>

    <main class="flex-1 w-full max-w-md mx-auto p-4">
      <!-- Post Originale -->
      <div class="bg-surface-elevated p-5 rounded-2xl mb-6">
        <div class="flex justify-between items-center mb-3">
          <div class="flex items-center gap-2">
            <div class="w-10 h-10 rounded-full bg-primary/20 flex items-center justify-center text-primary font-bold">
              {{ post.authorName[0] }}
            </div>
            <div class="flex flex-col">
              <span class="font-bold text-sm text-white leading-tight">{{ post.authorName }}</span>
              <span class="text-[11px] text-primary leading-tight">🏎️ {{ post.authorVehicle }}</span>
            </div>
          </div>
          <span class="text-[11px] bg-background-dark px-2 py-1 rounded-lg text-text-secondary border border-surface-elevated">{{ post.groupIcon }} {{ post.groupName }}</span>
        </div>
        
        <h2 class="text-lg font-bold text-white mb-2">{{ post.title }}</h2>
        <p class="text-sm text-text-secondary leading-relaxed mb-4">{{ post.body }}</p>
        
        <div class="flex items-center gap-4 border-t border-surface pt-3 mt-2">
          <div class="flex items-center gap-1 text-text-secondary cursor-pointer hover:text-primary transition-colors">
            <IconUpvote class="text-lg" />
            <span class="text-xs font-bold">{{ post.upvotes }}</span>
          </div>
          <div class="flex items-center gap-1 text-text-secondary">
            <IconComment class="text-lg" />
            <span class="text-xs font-bold">{{ comments.length }}</span>
          </div>
          <span class="text-[10px] text-text-muted ml-auto">{{ post.createdAt }}</span>
        </div>
      </div>

      <h3 class="text-white font-bold mb-4 px-1">Commenti ({{ comments.length }})</h3>

      <!-- Lista Commenti -->
      <div class="flex flex-col gap-4">
        <div 
          v-for="comment in comments" 
          :key="comment.id"
          class="flex gap-3"
        >
          <div class="w-8 h-8 shrink-0 rounded-full bg-surface flex items-center justify-center text-text-secondary text-xs font-bold">
            {{ comment.authorName[0] }}
          </div>
          <div class="flex-1 bg-surface-elevated rounded-2xl rounded-tl-none p-3">
            <div class="flex justify-between items-center mb-1">
              <span class="font-bold text-[13px] text-white">{{ comment.authorName }} <span class="text-[10px] text-text-muted font-normal ml-1">{{ comment.createdAt }}</span></span>
            </div>
            <p class="text-[13px] text-text-secondary leading-tight">{{ comment.text }}</p>
          </div>
        </div>
      </div>
    </main>

    <!-- Barra Input Commento -->
    <div class="fixed bottom-0 w-full max-w-md mx-auto bg-surface border-t border-surface-elevated p-3 pb-safe-bottom z-50 flex items-center gap-2">
      <input 
        v-model="newComment"
        @keyup.enter="addComment"
        type="text" 
        placeholder="Aggiungi un commento..." 
        class="flex-1 bg-background-dark border border-surface-elevated rounded-full px-4 py-2.5 text-[14px] text-white outline-none focus:border-primary"
      />
      <button 
        @click="addComment"
        class="w-10 h-10 shrink-0 rounded-full bg-primary flex items-center justify-center disabled:opacity-50"
        :disabled="newComment.trim() === ''"
      >
        <IconSend class="text-background-dark text-lg ml-0.5" />
      </button>
    </div>
  </div>
</template>

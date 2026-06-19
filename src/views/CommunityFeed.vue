<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchPosts, toggleUpvote } from '../services/communityService'
import IconThumbUp from '~icons/mdi/thumb-up-outline'
import IconComment from '~icons/mdi/comment-outline'
import IconPlus from '~icons/mdi/plus'

const router = useRouter()
const categories = ['Tutti', 'Aiuto Patente', 'Motori & Auto', 'Quiz Impossibili']
const selectedCategory = ref('Tutti')
const posts = ref([])
const isLoading = ref(true)

const loadPosts = async () => {
  isLoading.value = true
  const cat = selectedCategory.value === 'Tutti' ? null : selectedCategory.value
  posts.value = await fetchPosts(cat)
  isLoading.value = false
}

const handleFilter = (cat) => {
  selectedCategory.value = cat
  loadPosts()
}

const handleUpvote = async (post) => {
  // Optimistic UI update
  post.upvotes++
  try {
    const newUpvotes = await toggleUpvote(post.id)
    post.upvotes = newUpvotes
  } catch (e) {
    post.upvotes-- // Rollback
  }
}

onMounted(() => {
  loadPosts()
})
</script>

<template>
  <div class="flex flex-col h-full bg-background-dark pt-safe-top">
    <!-- Header e Filtri -->
    <div class="p-4 bg-background-dark sticky top-0 z-10 border-b border-surface-elevated">
      <h1 class="text-3xl font-extrabold text-white mb-4">Community</h1>
      
      <div class="flex overflow-x-auto snap-x hide-scrollbar gap-2 pb-2">
        <button 
          v-for="cat in categories" 
          :key="cat"
          @click="handleFilter(cat)"
          class="snap-start whitespace-nowrap px-4 py-2 rounded-full font-bold text-sm transition-colors"
          :class="selectedCategory === cat ? 'bg-primary text-background-dark' : 'bg-surface-elevated text-text-secondary'"
        >
          {{ cat }}
        </button>
      </div>
    </div>

    <!-- Feed -->
    <div class="p-4 space-y-4 pb-24 relative">
      <div v-if="isLoading" class="text-center text-primary mt-10">Caricamento...</div>
      
      <div 
        v-else-if="posts.length > 0"
        v-for="post in posts" 
        :key="post.id"
        @click="router.push(`/post/${post.id}`)"
        class="bg-surface p-4 rounded-[20px] shadow-lg border border-surface-elevated cursor-pointer active:scale-95 transition-transform"
      >
        <div class="flex items-center gap-3 mb-3">
          <div class="w-10 h-10 rounded-full bg-surface-elevated flex items-center justify-center text-primary font-bold">
            {{ post.author_name?.[0] || 'U' }}
          </div>
          <div>
            <p class="font-bold text-white text-sm">{{ post.author_name || 'Anonimo' }}</p>
            <div class="flex items-center gap-1 text-[10px] text-primary">
              <span class="px-2 py-0.5 bg-primary/10 rounded-sm">{{ post.author_rank }}</span>
              <span v-if="post.vehicle">🏎️ {{ post.vehicle }}</span>
            </div>
          </div>
        </div>
        
        <p class="text-text-primary text-sm mb-4 leading-relaxed">{{ post.text }}</p>
        
        <div class="flex items-center gap-4 border-t border-surface-elevated pt-3 text-text-secondary" @click.stop>
          <button @click.stop="handleUpvote(post)" class="flex items-center gap-1 hover:text-primary transition-colors">
            <IconThumbUp class="text-lg" />
            <span class="text-sm font-bold">{{ post.upvotes }}</span>
          </button>
          <button @click.stop="router.push(`/post/${post.id}`)" class="flex items-center gap-1 hover:text-white transition-colors">
            <IconComment class="text-lg" />
            <span class="text-sm font-bold">Rispondi</span>
          </button>
        </div>
      </div>

      <div v-else class="text-center text-text-secondary mt-10">
        Nessun post trovato.
      </div>
    </div>
    
    <!-- FAB per creare post -->
    <button 
      @click="router.push('/create-post')"
      class="fixed bottom-24 right-6 w-14 h-14 bg-primary rounded-full shadow-[0_4px_20px_rgba(204,255,0,0.4)] flex items-center justify-center z-50 active:scale-90 transition-transform"
    >
      <IconPlus class="text-background-dark text-3xl" />
    </button>
  </div>
</template>

<style scoped>
.hide-scrollbar::-webkit-scrollbar {
  display: none;
}
.hide-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
</style>

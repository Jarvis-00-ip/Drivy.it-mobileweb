<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/useUserStore'
import IconTraffic from '~icons/mdi/traffic-light'
import IconSpeed from '~icons/mdi/speedometer'
import IconCar from '~icons/mdi/car'
import IconParking from '~icons/mdi/parking'
import IconBadge from '~icons/mdi/card-account-details'
import IconSafety from '~icons/mdi/medical-bag'
import IconBuild from '~icons/mdi/wrench'
import IconBook from '~icons/mdi/book-open-page-variant'

const router = useRouter()
const userStore = useUserStore()

const username = userStore.user?.email?.split('@')[0] || 'Pilota'

const mockNews = [
  { id: 1, title: 'Nuovo codice della strada: cosa cambia dal 2024 per i neopatentati.', image: 'https://images.unsplash.com/photo-1449965408869-eaa3f722e40d?q=80&w=400&auto=format&fit=crop' },
  { id: 2, title: 'Ibrido vs Elettrico: quale conviene scegliere come prima auto?', image: 'https://images.unsplash.com/photo-1593941707882-a5bba14938c7?q=80&w=400&auto=format&fit=crop' },
  { id: 3, title: 'Le 5 auto usate perfette per chi ha appena preso la patente.', image: 'https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?q=80&w=400&auto=format&fit=crop' }
]

const mockHotPosts = [
  { id: '1', authorName: 'Marco', authorVehicle: 'Fiat Panda', groupName: 'Esame di Pratica', groupIcon: '🚦', title: 'Ho passato l\'esame pratico oggi! Ecco le domande che mi ha fatto l\'esaminatore.' },
  { id: '2', authorName: 'Giulia99', authorVehicle: 'Lancia Ypsilon', groupName: 'Motori & Auto', groupIcon: '🏎️', title: 'Consigli per il parcheggio a S? Continuo a prendere il marciapiede...' }
]

const topics = [
  { id: 'segnali_pericolo', title: 'Segnali di Pericolo', icon: IconTraffic },
  { id: 'segnali_divieto', title: 'Segnali di Divieto', icon: IconTraffic },
  { id: 'limiti_velocita', title: 'Limiti di Velocità', icon: IconSpeed },
  { id: 'distanza_sicurezza', title: 'Distanza di Sicurezza', icon: IconSpeed },
  { id: 'norme_circolazione', title: 'Norme di Circolazione', icon: IconCar },
  { id: 'precedenza', title: 'Ordini di Precedenza', icon: IconCar },
  { id: 'sosta_fermata', title: 'Sosta e Fermata', icon: IconParking },
  { id: 'documenti_guida', title: 'Documenti di Guida', icon: IconBadge },
  { id: 'primo_soccorso', title: 'Primo Soccorso', icon: IconSafety },
  { id: 'manutenzione_veicolo', title: 'Manutenzione Veicolo', icon: IconBuild }
]

const startQuiz = (topicId) => {
  router.push(`/quiz-session?topic=${topicId}`)
}
</script>

<template>
  <div class="w-full flex flex-col pb-6">
    <!-- Saluto -->
    <div class="px-6 py-4">
      <h2 class="text-xl text-text-secondary">Ciao, {{ username }} 👋</h2>
    </div>

    <!-- Ultime dal mondo Auto -->
    <div class="mt-2">
      <h3 class="px-6 text-lg font-bold text-white mb-3">Ultime dal mondo Auto</h3>
      <div class="flex overflow-x-auto snap-x hide-scrollbar px-6 gap-4 pb-4">
        <div 
          v-for="news in mockNews" 
          :key="news.id"
          class="snap-start min-w-[220px] w-[220px] bg-surface-elevated rounded-2xl overflow-hidden shadow-lg border border-surface-elevated"
        >
          <div class="h-24 w-full bg-surface">
            <img :src="news.image" class="w-full h-full object-cover" alt="News Image" />
          </div>
          <div class="p-3">
            <p class="text-sm font-semibold text-white line-clamp-2 leading-tight">{{ news.title }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Dalla Community -->
    <div class="px-6 mt-6">
      <div class="flex justify-between items-center mb-3">
        <h3 class="text-lg font-bold text-white">Dalla Community</h3>
        <span @click="router.push('/community')" class="text-primary font-bold text-sm cursor-pointer">Vedi tutti</span>
      </div>
      <div class="flex flex-col gap-3">
        <div 
          v-for="post in mockHotPosts" 
          :key="post.id"
          class="bg-surface-elevated rounded-xl p-4 shadow-sm"
        >
          <div class="flex justify-between items-center mb-1">
            <div class="flex items-center gap-1">
              <span class="font-bold text-sm text-white">{{ post.authorName }}</span>
              <span class="text-[10px] text-primary"> • 🏎️ {{ post.authorVehicle }}</span>
            </div>
            <span class="text-[10px] text-text-secondary">{{ post.groupIcon }} {{ post.groupName }}</span>
          </div>
          <p class="text-[15px] font-semibold text-white leading-tight">{{ post.title }}</p>
        </div>
      </div>
    </div>

    <!-- Quiz per Argomento -->
    <div class="px-6 mt-8">
      <h3 class="text-2xl font-extrabold text-white mb-1">Quiz per Argomento</h3>
      <p class="text-sm text-text-secondary mb-4">Tieni premuto su un argomento per creare un quiz misto.</p>
      
      <div class="grid grid-cols-2 gap-3">
        <div 
          v-for="topic in topics" 
          :key="topic.id"
          @click="startQuiz(topic.id)"
          class="bg-surface-elevated rounded-2xl p-4 h-32 flex flex-col justify-center active:scale-95 transition-transform"
        >
          <div class="w-10 h-10 rounded-xl bg-primary/15 flex items-center justify-center mb-3">
            <component :is="topic.icon" class="text-primary text-xl" />
          </div>
          <p class="text-sm font-semibold text-white leading-tight line-clamp-3">{{ topic.title }}</p>
        </div>
      </div>
    </div>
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

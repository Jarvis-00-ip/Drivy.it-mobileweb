<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import IconBack from '~icons/mdi/arrow-left'
import IconCalendar from '~icons/mdi/calendar-blank'
import IconCar from '~icons/mdi/car'

const router = useRouter()

// Mock data
const lessons = ref([
  { id: 1, date: '15 Ott', time: '14:30', title: 'Guida Pratica', instructor: 'Marco (Istruttore)', type: 'practice' },
  { id: 2, date: '18 Ott', time: '17:00', title: 'Teoria: Precedenze', instructor: 'Aula 2', type: 'theory' },
  { id: 3, date: '22 Ott', time: '09:00', title: 'Esame di Teoria', instructor: 'Motorizzazione', type: 'exam' }
])
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background-dark text-text-primary">
    <!-- TopBar -->
    <header class="w-full max-w-md mx-auto bg-background-dark px-4 py-3 flex items-center shadow-sm z-10 sticky top-0 border-b border-surface-elevated">
      <IconBack @click="router.back()" class="text-white text-2xl mr-3 cursor-pointer" />
      <h1 class="text-white font-extrabold text-lg">Il Mio Calendario</h1>
    </header>

    <main class="flex-1 w-full max-w-md mx-auto p-4 pb-20">
      <div class="bg-primary/10 border border-primary/20 rounded-2xl p-5 flex items-center mb-6">
        <IconCalendar class="text-primary text-4xl mr-4" />
        <div>
          <h2 class="text-white font-bold text-lg leading-tight">Prossimi Appuntamenti</h2>
          <p class="text-text-secondary text-sm">Le tue lezioni prenotate in autoscuola.</p>
        </div>
      </div>

      <div class="flex flex-col gap-4">
        <div 
          v-for="lesson in lessons" 
          :key="lesson.id"
          class="bg-surface-elevated rounded-2xl p-4 flex items-center shadow-sm"
        >
          <div class="flex flex-col items-center justify-center w-14 shrink-0 border-r border-surface-elevated pr-4 mr-4">
            <span class="text-primary font-bold text-sm leading-none">{{ lesson.date.split(' ')[0] }}</span>
            <span class="text-white text-xs uppercase">{{ lesson.date.split(' ')[1] }}</span>
          </div>
          <div class="flex-1">
            <div class="flex items-center gap-2 mb-0.5">
              <span 
                class="w-2 h-2 rounded-full"
                :class="{
                  'bg-success': lesson.type === 'practice',
                  'bg-primary': lesson.type === 'theory',
                  'bg-error': lesson.type === 'exam'
                }"
              ></span>
              <h3 class="text-white font-bold text-[15px]">{{ lesson.title }}</h3>
            </div>
            <p class="text-text-secondary text-[13px]">{{ lesson.time }} • {{ lesson.instructor }}</p>
          </div>
          <IconCar v-if="lesson.type === 'practice'" class="text-text-muted text-xl" />
        </div>

        <div v-if="lessons.length === 0" class="text-center p-8">
          <p class="text-text-secondary">Nessun appuntamento in programma.</p>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import IconTraffic from '~icons/mdi/traffic-light'
import IconSpeed from '~icons/mdi/speedometer'
import IconCar from '~icons/mdi/car'
import IconParking from '~icons/mdi/parking'
import IconBadge from '~icons/mdi/card-account-details'
import IconSafety from '~icons/mdi/medical-bag'
import IconBuild from '~icons/mdi/wrench'
import IconChevronRight from '~icons/mdi/chevron-right'

const router = useRouter()

const chapters = [
  { id: 1, title: 'Segnali di Pericolo', desc: 'Segnali di pericolo e precedenza', icon: IconTraffic },
  { id: 2, title: 'Limiti di Velocità', desc: 'Distanza di sicurezza e limiti', icon: IconSpeed },
  { id: 3, title: 'Norme di Circolazione', desc: 'Semafori, agenti e norme', icon: IconCar },
  { id: 4, title: 'Sosta e Fermata', desc: 'Regole per il parcheggio', icon: IconParking },
  { id: 5, title: 'Documenti di Guida', desc: 'Patente e responsabilità', icon: IconBadge },
  { id: 6, title: 'Primo Soccorso', desc: 'Incidenti e primo soccorso', icon: IconSafety },
  { id: 7, title: 'Manutenzione Veicolo', desc: 'Motore, spie e manutenzione', icon: IconBuild }
]

const openChapter = (chapterId) => {
  router.push(`/theory/${chapterId}`)
}
</script>

<template>
  <div class="w-full flex flex-col p-6 gap-4">
    <div>
      <h2 class="text-3xl font-extrabold text-white mb-1">Teoria</h2>
      <p class="text-sm text-text-secondary mb-2">Studia il manuale completo per prepararti al meglio.</p>
    </div>

    <div class="flex flex-col gap-3">
      <div 
        v-for="chapter in chapters" 
        :key="chapter.id"
        @click="openChapter(chapter.id)"
        class="w-full bg-surface-elevated rounded-[14px] p-4 flex items-center cursor-pointer active:scale-95 transition-transform"
      >
        <div class="w-11 h-11 rounded-xl bg-primary/15 flex items-center justify-center shrink-0">
          <component :is="chapter.icon" class="text-primary text-xl" />
        </div>
        <div class="ml-3.5 flex-1">
          <h4 class="font-semibold text-[15px] text-white leading-tight mb-0.5">{{ chapter.title }}</h4>
          <p class="text-text-secondary text-[12px] leading-tight">{{ chapter.desc }}</p>
        </div>
        <IconChevronRight class="text-text-secondary text-lg" />
      </div>
    </div>
  </div>
</template>

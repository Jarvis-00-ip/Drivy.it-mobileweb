<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/useUserStore'
import { auth } from '../firebase'
import { signOut } from 'firebase/auth'

import IconBook from '~icons/mdi/book-open-page-variant'
import IconChart from '~icons/mdi/chart-pie'
import IconShield from '~icons/mdi/shield-check'
import IconCar from '~icons/mdi/car'
import IconPerson from '~icons/mdi/account'
import IconSchool from '~icons/mdi/school'
import IconUp from '~icons/mdi/chevron-up'
import IconDown from '~icons/mdi/chevron-down'
import IconEdit from '~icons/mdi/pencil'

const router = useRouter()
const userStore = useUserStore()

const username = ref(userStore.user?.email?.split('@')[0] || 'Pilota')
const isEditing = ref(false)

const sections = ref({
  study: false,
  stats: false,
  personal: false,
  school: false,
  garage: false
})

const toggleSection = (sec) => {
  sections.value[sec] = !sections.value[sec]
}

const handleLogout = async () => {
  try {
    await signOut(auth)
    router.push('/login')
  } catch (error) {
    console.error("Logout error", error)
  }
}
</script>

<template>
  <div class="w-full flex flex-col p-6 items-center">
    <h2 class="text-3xl font-extrabold text-white w-full text-left mb-6">Profilo</h2>

    <!-- Avatar -->
    <div class="w-24 h-24 rounded-full bg-primary/15 flex items-center justify-center mb-4">
      <span class="text-4xl font-extrabold text-primary">{{ username[0].toUpperCase() }}</span>
    </div>

    <!-- Nome Utente -->
    <div class="flex items-center gap-2 mb-1">
      <h3 v-if="!isEditing" class="text-2xl font-extrabold text-white">{{ username }}</h3>
      <input v-else v-model="username" @blur="isEditing = false" class="bg-surface text-white px-2 py-1 rounded text-2xl font-extrabold outline-none focus:border-primary border border-surface-elevated" autofocus />
      <IconEdit v-if="!isEditing" @click="isEditing = true" class="text-primary cursor-pointer" />
    </div>
    <p class="text-[13px] text-text-secondary mb-8">{{ userStore.user?.email || '' }}</p>

    <!-- Progresso Studio -->
    <div class="w-full mb-6">
      <div 
        @click="toggleSection('study')"
        class="bg-surface-elevated rounded-[16px] p-5 flex flex-col cursor-pointer transition-colors"
      >
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <IconBook class="text-primary text-xl" />
            <span class="font-bold text-lg text-white">Progresso Studio</span>
          </div>
          <IconUp v-if="sections.study" class="text-white text-xl" />
          <IconDown v-else class="text-white text-xl" />
        </div>
        
        <div v-show="sections.study" class="pt-6 flex flex-col items-center">
          <div class="w-28 h-28 rounded-full border-8 border-primary flex items-center justify-center mb-4">
            <span class="text-2xl font-extrabold text-white">45%</span>
          </div>
          <p class="text-sm text-text-secondary">10 di 24 capitoli completati</p>
        </div>
      </div>
    </div>

    <!-- Statistiche -->
    <div class="w-full mb-6">
      <div 
        @click="toggleSection('stats')"
        class="bg-surface-elevated rounded-[16px] p-5 flex flex-col cursor-pointer transition-colors"
      >
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <IconChart class="text-primary text-xl" />
            <span class="font-bold text-lg text-white">Le tue statistiche</span>
          </div>
          <IconUp v-if="sections.stats" class="text-white text-xl" />
          <IconDown v-else class="text-white text-xl" />
        </div>
        
        <div v-show="sections.stats" class="pt-6 flex flex-col">
          <h4 class="font-bold text-white mb-3">Errori per Argomento</h4>
          <div class="flex items-center justify-between py-2 border-b border-white/10">
            <span class="text-sm text-white">Limiti di velocità</span>
            <div class="w-7 h-7 rounded-full bg-error flex items-center justify-center text-white text-xs font-bold">5</div>
          </div>
          <div class="flex items-center justify-between py-2 border-b border-white/10">
            <span class="text-sm text-white">Precedenza</span>
            <div class="w-7 h-7 rounded-full bg-error flex items-center justify-center text-white text-xs font-bold">3</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Saldo Punti (Link esterno finto) -->
    <div class="w-full mb-6">
      <div class="bg-surface-elevated rounded-[20px] p-5 flex items-center cursor-pointer active:scale-95 transition-transform">
        <div class="w-12 h-12 rounded-full bg-primary/20 flex items-center justify-center shrink-0">
          <IconShield class="text-primary text-2xl" />
        </div>
        <div class="ml-4 flex-1">
          <h4 class="font-bold text-white text-base">Controlla Saldo Punti</h4>
          <p class="text-text-secondary text-[12px] mt-0.5 leading-tight">Accedi al Portale dell'Automobilista tramite SPID</p>
        </div>
      </div>
    </div>

    <!-- Dati Personali -->
    <div class="w-full mb-6">
      <div 
        @click="toggleSection('personal')"
        class="bg-surface-elevated rounded-[16px] p-5 flex flex-col cursor-pointer transition-colors"
      >
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <IconPerson class="text-primary text-xl" />
            <span class="font-bold text-lg text-white">Dati Personali (Facoltativo)</span>
          </div>
          <IconUp v-if="sections.personal" class="text-white text-xl" />
          <IconDown v-else class="text-white text-xl" />
        </div>
        
        <div v-show="sections.personal" class="pt-6 flex flex-col gap-4" @click.stop>
          <input type="number" placeholder="Età" class="w-full bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary" />
          <select class="w-full bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary">
            <option>Preferisco non specificare</option>
            <option>Uomo</option>
            <option>Donna</option>
          </select>
          <input type="text" placeholder="Provenienza (es. Roma)" class="w-full bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary" />
          
          <button class="w-full bg-primary text-background-dark font-bold py-3 rounded-xl mt-2">
            Salva Anagrafica
          </button>
        </div>
      </div>
    </div>

    <!-- La Mia Autoscuola -->
    <div class="w-full mb-6">
      <div 
        @click="toggleSection('school')"
        class="bg-surface-elevated rounded-[16px] p-5 flex flex-col cursor-pointer transition-colors"
      >
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <IconSchool class="text-primary text-xl" />
            <span class="font-bold text-lg text-white">La Mia Autoscuola</span>
          </div>
          <IconUp v-if="sections.school" class="text-white text-xl" />
          <IconDown v-else class="text-white text-xl" />
        </div>
        
        <div v-show="sections.school" class="pt-6 flex flex-col gap-3" @click.stop>
          <p class="text-sm text-text-secondary">Inserisci il codice di 6 caratteri fornito dalla tua autoscuola per associarti.</p>
          <input type="text" placeholder="Codice Autoscuola" maxlength="6" class="w-full uppercase bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary" />
          <button class="w-full bg-surface-elevated border border-primary text-primary font-bold py-3 rounded-xl mb-3">
            Associa
          </button>
          
          <div class="w-full h-[1px] bg-white/10 my-1"></div>
          
          <button @click="router.push('/calendar')" class="w-full bg-primary text-background-dark font-bold py-3 rounded-xl mt-1">
            Vedi il mio Calendario
          </button>
        </div>
      </div>
    </div>

    <!-- Il Mio Garage -->
    <div class="w-full mb-10">
      <div 
        @click="toggleSection('garage')"
        class="bg-surface-elevated rounded-[16px] p-5 flex flex-col cursor-pointer transition-colors"
      >
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <IconCar class="text-primary text-xl" />
            <span class="font-bold text-lg text-white">Il Mio Garage</span>
          </div>
          <IconUp v-if="sections.garage" class="text-white text-xl" />
          <IconDown v-else class="text-white text-xl" />
        </div>
        
        <div v-show="sections.garage" class="pt-6 flex flex-col gap-3" @click.stop>
          <input type="text" placeholder="Marca (es. BMW)" class="w-full bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary" />
          <input type="text" placeholder="Modello (es. 3 Series)" class="w-full bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary" />
          <input type="number" placeholder="Anno di immatricolazione (es. 1993)" class="w-full bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary" />
          <input type="text" placeholder="Cilindrata/Motore (es. 1800cc)" class="w-full bg-background-dark border border-surface-elevated rounded-xl px-4 py-3 text-white outline-none focus:border-primary" />
          <button class="w-full bg-primary text-background-dark font-bold py-3 rounded-xl mt-2">
            Salva Veicolo
          </button>
        </div>
      </div>
    </div>

    <button 
      @click="handleLogout"
      class="w-full text-error font-bold py-4 rounded-xl border border-error/50 active:bg-error/10 transition-colors mb-8"
    >
      Esci dall'account
    </button>
  </div>
</template>

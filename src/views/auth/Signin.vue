<script setup>
import { ref } from 'vue'
import { auth } from '../../firebase'
import { signInWithEmailAndPassword } from 'firebase/auth'
import { useRouter } from 'vue-router'

const email = ref('')
const password = ref('')
const errorMsg = ref('')
const isLoading = ref(false)
const router = useRouter()

const handleLogin = async () => {
  if (!email.value || !password.value) {
    errorMsg.value = 'Inserisci email e password'
    return
  }
  
  try {
    isLoading.value = true
    errorMsg.value = ''
    await signInWithEmailAndPassword(auth, email.value, password.value)
    router.push('/')
  } catch (error) {
    errorMsg.value = 'Credenziali non valide o errore di rete.'
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-background-dark text-text-primary flex flex-col justify-center px-6">
    <div class="mb-10 text-center">
      <h1 class="text-4xl font-bold text-primary mb-2">Drivy</h1>
      <p class="text-text-secondary">Accedi per continuare a studiare</p>
    </div>

    <form @submit.prevent="handleLogin" class="flex flex-col gap-4">
      <div>
        <label class="block text-sm font-medium text-text-secondary mb-1">Email</label>
        <input 
          v-model="email" 
          type="email" 
          class="w-full bg-surface border border-surface-elevated rounded-2xl px-4 py-4 text-white focus:outline-none focus:border-primary transition-colors"
          placeholder="es. mario.rossi@email.com"
        />
      </div>

      <div>
        <label class="block text-sm font-medium text-text-secondary mb-1">Password</label>
        <input 
          v-model="password" 
          type="password" 
          class="w-full bg-surface border border-surface-elevated rounded-2xl px-4 py-4 text-white focus:outline-none focus:border-primary transition-colors"
          placeholder="Scrivi la tua password"
        />
      </div>

      <p v-if="errorMsg" class="text-error text-sm text-center mt-2">{{ errorMsg }}</p>

      <button 
        type="submit" 
        :disabled="isLoading"
        class="w-full bg-primary text-background-dark font-bold text-lg rounded-full py-4 mt-6 hover:bg-opacity-90 transition-opacity disabled:opacity-50"
      >
        {{ isLoading ? 'Accesso in corso...' : 'Accedi' }}
      </button>
    </form>

    <p class="text-center mt-8 text-text-secondary">
      Non hai un account? 
      <router-link to="/register" class="text-primary font-bold">Registrati</router-link>
    </p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { auth, db } from '../../firebase'
import { createUserWithEmailAndPassword } from 'firebase/auth'
import { doc, setDoc, serverTimestamp } from 'firebase/firestore'
import { useRouter } from 'vue-router'

const email = ref('')
const password = ref('')
const displayName = ref('')
const errorMsg = ref('')
const isLoading = ref(false)
const router = useRouter()

const handleSignup = async () => {
  if (!email.value || !password.value || !displayName.value) {
    errorMsg.value = 'Compila tutti i campi'
    return
  }
  
  try {
    isLoading.value = true
    errorMsg.value = ''
    
    const userCredential = await createUserWithEmailAndPassword(auth, email.value, password.value)
    const user = userCredential.user
    
    // Create user document in Firestore complying with the B2B Dashboard contract
    await setDoc(doc(db, 'users', user.uid), {
      id: user.uid,
      email: user.email,
      displayName: displayName.value,
      firstName: '',
      lastName: '',
      school_id: null,
      created_at: serverTimestamp(),
      last_login: serverTimestamp()
    })
    
    router.push('/')
  } catch (error) {
    errorMsg.value = error.message || 'Errore durante la registrazione.'
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-background-dark text-text-primary flex flex-col justify-center px-6">
    <div class="mb-10 text-center">
      <h1 class="text-4xl font-bold text-primary mb-2">Registrati</h1>
      <p class="text-text-secondary">Crea un account per iniziare</p>
    </div>

    <form @submit.prevent="handleSignup" class="flex flex-col gap-4">
      <div>
        <label class="block text-sm font-medium text-text-secondary mb-1">Nome completo</label>
        <input 
          v-model="displayName" 
          type="text" 
          class="w-full bg-surface border border-surface-elevated rounded-2xl px-4 py-4 text-white focus:outline-none focus:border-primary transition-colors"
          placeholder="es. Mario Rossi"
        />
      </div>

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
          placeholder="Minimo 6 caratteri"
        />
      </div>

      <p v-if="errorMsg" class="text-error text-sm text-center mt-2">{{ errorMsg }}</p>

      <button 
        type="submit" 
        :disabled="isLoading"
        class="w-full bg-primary text-background-dark font-bold text-lg rounded-full py-4 mt-6 hover:bg-opacity-90 transition-opacity disabled:opacity-50"
      >
        {{ isLoading ? 'Creazione in corso...' : 'Registrati' }}
      </button>
    </form>

    <p class="text-center mt-8 text-text-secondary">
      Hai già un account? 
      <router-link to="/login" class="text-primary font-bold">Accedi</router-link>
    </p>
  </div>
</template>

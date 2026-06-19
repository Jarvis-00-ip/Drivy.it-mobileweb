<script setup>
import BottomNav from '../components/BottomNav.vue'
import IconCar from '~icons/mdi/car'
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background-dark text-text-primary pb-20 pt-safe-top">
    <!-- TopAppBar Parity -->
    <header class="w-full max-w-md mx-auto bg-background-dark px-4 py-3 flex items-center shadow-sm z-10 sticky top-0">
      <IconCar class="text-primary text-2xl mr-2" />
      <h1 class="text-primary font-extrabold tracking-tight text-xl">DRIVY.IT</h1>
    </header>

    <main class="flex-1 w-full max-w-md mx-auto overflow-y-auto">
      <router-view />
    </main>
    <BottomNav class="max-w-md mx-auto" />
  </div>
</template>

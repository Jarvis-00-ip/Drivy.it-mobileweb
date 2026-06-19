<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import IconBook from '~icons/mdi/book-open-page-variant'
import IconHome from '~icons/mdi/home'
import IconExam from '~icons/mdi/clipboard-text'
import IconForum from '~icons/mdi/forum'
import IconPerson from '~icons/mdi/account'

const route = useRoute()

const navItems = [
  { name: 'Teoria', path: '/theory', icon: IconBook },
  { name: 'Home', path: '/', icon: IconHome },
  { name: 'Esame', path: '/exam', icon: IconExam },
  { name: 'Community', path: '/community', icon: IconForum },
  { name: 'Profilo', path: '/profile', icon: IconPerson },
]

const isActive = (path) => route.path === path
</script>

<template>
  <nav class="fixed bottom-0 w-full bg-surface border-t border-surface-elevated pb-safe-bottom pt-2 px-2 flex justify-around items-center z-50">
    <router-link
      v-for="item in navItems"
      :key="item.name"
      :to="item.path"
      class="flex flex-col items-center justify-center w-full py-1 text-[11px] font-medium transition-all duration-200"
      :class="isActive(item.path) ? 'text-primary scale-110' : 'text-text-secondary scale-100'"
    >
      <component :is="item.icon" class="text-2xl mb-1 transition-colors duration-200" />
      <span>{{ item.name }}</span>
    </router-link>
  </nav>
</template>

<style scoped>
</style>

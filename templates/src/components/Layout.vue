<script setup>
import { ref, watch, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'
import { FwbSidebar, FwbSidebarLogo, FwbSidebarItem, FwbSidebarItemGroup, FwbButton } from 'flowbite-vue'

// Add an entry here after adding its child route (use the route's name)
// `icon` is the path of a 24x24 outline SVG
const items = [
  { name: 'dashboard', label: 'Dashboard', icon: 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z' },
]

const logo = `${import.meta.env.BASE_URL}favicon.ico`

const route = useRoute()
const open = ref(false) // only matters below 1024px

// auto-hide after navigating
watch(() => route.fullPath, () => (open.value = false))

const onKey = (e) => {
  if (e.key === 'Escape') open.value = false
}
onMounted(() => window.addEventListener('keydown', onKey))
onUnmounted(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <div class="min-h-screen bg-white dark:bg-gray-900">
    <div v-if="open" class="fixed inset-0 z-30 bg-gray-900/50 lg:hidden" @click="open = false" />

    <div
      class="fixed inset-y-0 left-0 z-40 w-64 transition-[translate,visibility] duration-300 lg:visible lg:translate-x-0"
      :class="open ? 'visible translate-x-0' : 'invisible -translate-x-full'"
    >
      <FwbSidebar>
        <FwbSidebarLogo name="My App" :logo="logo" tag="router-link" :link="{ name: 'dashboard' }" />

        <FwbSidebarItem
          v-for="item in items"
          :key="item.name"
          tag="router-link"
          :link="{ name: item.name }"
          class="rounded-none!"
          :class="route.name === item.name && 'bg-gray-200 dark:bg-gray-700'"
          @click="open = false"
        >
          <template #icon>
            <svg class="h-5 w-5 text-gray-500 dark:text-gray-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
              <path :d="item.icon" />
            </svg>
          </template>
          {{ item.label }}
        </FwbSidebarItem>

        <FwbSidebarItemGroup border>
          <FwbSidebarItem tag="router-link" :link="{ name: 'login' }">
            <template #icon>
              <svg class="h-5 w-5 text-gray-500 dark:text-gray-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
                <path d="M14 4h5v16h-5M4 12h11M11 8l4 4-4 4" />
              </svg>
            </template>
            Log out
          </FwbSidebarItem>
        </FwbSidebarItemGroup>
      </FwbSidebar>
    </div>

    <div class="lg:ml-64">
      <header class="sticky top-0 z-20 border-b border-gray-200 bg-white px-4 py-3 lg:hidden dark:border-gray-700 dark:bg-gray-900">
        <FwbButton color="light" size="sm" aria-label="Open menu" @click="open = true">☰</FwbButton>
      </header>

      <main class="p-4 text-gray-700 lg:p-6 dark:text-gray-300">
        <router-view />
      </main>
    </div>
  </div>
</template>
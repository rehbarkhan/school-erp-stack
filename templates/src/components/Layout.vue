<script setup>
import { ref, watch, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'
import { FwbSidebar, FwbSidebarLogo, FwbSidebarItem, FwbSidebarItemGroup, FwbButton } from 'flowbite-vue'
import { LayoutDashboard, LogOut, Menu, User, Users, ShieldCheck } from '@lucide/vue'

// Add an entry here after adding its child route (use the route's name)
// `heading` is optional, `icon` is a Lucide component
const sections = [
  {
    items: [{ name: 'dashboard', label: 'Dashboard', icon: LayoutDashboard }],
  },
  {
    heading: 'Accounts',
    items: [
      { name: 'user', label: 'Users', icon: User },
    ],
  },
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

        <FwbSidebarItemGroup
          v-for="(section, index) in sections"
          :key="section.heading ?? index"
          :border="index > 0"
        >
          <li v-if="section.heading" class="px-2 text-xs font-semibold uppercase tracking-wider text-gray-400 dark:text-gray-500">
            {{ section.heading }}
          </li>

          <FwbSidebarItem
            v-for="item in section.items"
            :key="item.name"
            tag="router-link"
            :link="{ name: item.name }"
            class="rounded-none!"
            :class="route.name === item.name && 'bg-gray-200 dark:bg-gray-700'"
            @click="open = false"
          >
            <template #icon>
              <component :is="item.icon" class="h-5 w-5 text-gray-500 dark:text-gray-400" aria-hidden="true" />
            </template>
            {{ item.label }}
          </FwbSidebarItem>
        </FwbSidebarItemGroup>

        <FwbSidebarItemGroup border>
          <FwbSidebarItem tag="router-link" :link="{ name: 'login' }">
            <template #icon>
              <LogOut class="h-5 w-5 text-gray-500 dark:text-gray-400" aria-hidden="true" />
            </template>
            Log out
          </FwbSidebarItem>
        </FwbSidebarItemGroup>
      </FwbSidebar>
    </div>

    <div class="lg:ml-64">
      <header class="sticky top-0 z-20 border-b border-gray-200 bg-white px-4 py-3 lg:hidden dark:border-gray-700 dark:bg-gray-900">
        <FwbButton color="light" size="sm" aria-label="Open menu" @click="open = true">
          <Menu class="h-5 w-5" aria-hidden="true" />
        </FwbButton>
      </header>

      <main class="container mx-auto p-4 text-gray-700 lg:p-6 dark:text-gray-300">
        <router-view />
      </main>
    </div>
  </div>
</template>
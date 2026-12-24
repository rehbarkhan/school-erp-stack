<script setup>
import { reactive, ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useUserService } from '@/services/account/user';
import {
  FwbAlert,
  FwbButton,
  FwbInput,
  FwbModal,
  FwbPagination,
  FwbSpinner,
  FwbTable,
  FwbTableBody,
  FwbTableCell,
  FwbTableHead,
  FwbTableHeadCell,
  FwbTableRow,
} from 'flowbite-vue';

const service = reactive(useUserService());
const router = useRouter();

const filterFields = [
  { key: 'filter_id', label: 'ID', type: 'number' },
  { key: 'filter_username', label: 'Username', type: 'text' },
  { key: 'filter_first_name', label: 'First name', type: 'text' },
  { key: 'filter_last_name', label: 'Last name', type: 'text' },
];

const showFilter = ref(false);
const draft = reactive({}); // edited in the modal, applied only on submit

const activeFilters = computed(() => filterFields.filter((f) => service[f.key]));

const rangeText = computed(() => {
  if (!service.totalObject) return 'No users';
  const start = (service.currentPageNumber - 1) * service.pageSize + 1;
  const end = start + service.users.length - 1;
  return `Showing ${start}–${end} of ${service.totalObject} users`;
});

function reload() {
  service.currentPageNumber = 1;
  service.fetchUsers();
}

function openFilter() {
  filterFields.forEach((f) => (draft[f.key] = service[f.key]));
  showFilter.value = true;
}

function applyFilters() {
  filterFields.forEach((f) => (service[f.key] = String(draft[f.key] ?? '').trim()));
  showFilter.value = false;
  reload();
}

function removeFilter(key) {
  service[key] = '';
  reload();
}

function clearFilters() {
  filterFields.forEach((f) => (service[f.key] = draft[f.key] = ''));
  showFilter.value = false;
  reload();
}

function changePage(page) {
  service.currentPageNumber = page;
  service.fetchUsers();
}

function editUser(id) {
  router.push({ name: 'user-details', params: { id } }); // use your route name
}

const fullName = (u) => [u.first_name, u.last_name].filter(Boolean).join(' ') || '—';
const initials = (u) =>
  ((u.first_name?.[0] ?? '') + (u.last_name?.[0] ?? '') || u.username.slice(0, 2)).toUpperCase();

onMounted(() => service.fetchUsers());
</script>

<template>
  <div class="space-y-4">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div>
        <h1 class="text-2xl font-semibold text-gray-900 dark:text-white">Users</h1>
        <p class="text-sm text-gray-500 dark:text-gray-400">Manage and view all user records.</p>
      </div>
      <fwb-button color="alternative" @click="openFilter">
        Filter<span v-if="activeFilters.length"> ({{ activeFilters.length }})</span>
      </fwb-button>
    </div>

    <div v-if="activeFilters.length" class="flex flex-wrap items-center gap-2 text-sm">
      <button
        v-for="f in activeFilters"
        :key="f.key"
        type="button"
        class="rounded-full bg-blue-50 px-3 py-1 text-blue-700 hover:bg-blue-100 dark:bg-blue-900/40 dark:text-blue-300"
        :aria-label="`Remove ${f.label} filter`"
        @click="removeFilter(f.key)"
      >
        {{ f.label }}: {{ service[f.key] }} ✕
      </button>
      <button type="button" class="text-gray-500 underline dark:text-gray-400" @click="clearFilters">
        Clear all
      </button>
    </div>

    <fwb-alert v-if="service.error" type="danger">
      Unable to fetch users.
      <button type="button" class="ml-2 font-semibold underline" @click="service.fetchUsers()">Try again</button>
    </fwb-alert>

    <div v-else class="overflow-hidden rounded-lg border border-gray-200 bg-white dark:border-gray-700 dark:bg-gray-800">
      <div v-if="service.loading" class="flex justify-center py-16">
        <fwb-spinner size="8" />
      </div>

      <div v-else-if="!service.users.length" class="py-16 text-center text-gray-500 dark:text-gray-400">
        No users found. {{ activeFilters.length ? 'Try changing your filters.' : '' }}
      </div>

      <div v-else class="overflow-x-auto">
        <fwb-table hoverable>
          <fwb-table-head>
            <fwb-table-head-cell>ID</fwb-table-head-cell>
            <fwb-table-head-cell>User</fwb-table-head-cell>
            <fwb-table-head-cell>Email</fwb-table-head-cell>
            <fwb-table-head-cell>Action</fwb-table-head-cell>
          </fwb-table-head>
          <fwb-table-body>
            <fwb-table-row v-for="user in service.users" :key="user.id">
              <fwb-table-cell>{{ user.id }}</fwb-table-cell>
              <fwb-table-cell>
                <div class="flex items-center gap-3">
                  <span class="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-blue-100 text-xs font-semibold text-blue-700 dark:bg-blue-900 dark:text-blue-200">
                    {{ initials(user) }}
                  </span>
                  <div>
                    <div class="font-medium text-gray-900 dark:text-white">{{ fullName(user) }}</div>
                    <div class="text-sm text-gray-500 dark:text-gray-400">{{ user.username }}</div>
                  </div>
                </div>
              </fwb-table-cell>
              <fwb-table-cell>{{ user.email || '—' }}</fwb-table-cell>
              <fwb-table-cell>
                <fwb-button size="xs" color="alternative" @click="editUser(user.id)">Edit</fwb-button>
              </fwb-table-cell>
            </fwb-table-row>
          </fwb-table-body>
        </fwb-table>
      </div>

      <div class="flex flex-wrap items-center justify-between gap-3 border-t border-gray-200 px-4 py-3 dark:border-gray-700">
        <span class="text-sm text-gray-500 dark:text-gray-400">{{ rangeText }}</span>
        <fwb-pagination
          v-if="service.totalPages > 1"
          :model-value="service.currentPageNumber"
          :total-pages="service.totalPages"
          @update:model-value="changePage"
        />
      </div>
    </div>

    <fwb-modal v-if="showFilter" size="md" @close="showFilter = false">
      <template #header>
        <h3 class="text-lg font-semibold text-gray-900 dark:text-white">Filter users</h3>
      </template>
      <template #body>
        <form id="user-filter" class="grid gap-4 sm:grid-cols-2" @submit.prevent="applyFilters">
          <fwb-input
            v-for="f in filterFields"
            :key="f.key"
            v-model="draft[f.key]"
            :label="f.label"
            :type="f.type"
          />
          <button type="submit" class="hidden">Apply</button>
        </form>
      </template>
      <template #footer>
        <div class="flex justify-end gap-2">
          <fwb-button color="alternative" @click="clearFilters">Clear all</fwb-button>
          <fwb-button @click="applyFilters">Apply filters</fwb-button>
        </div>
      </template>
    </fwb-modal>
  </div>
</template>
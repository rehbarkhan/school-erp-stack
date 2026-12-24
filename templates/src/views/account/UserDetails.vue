<script setup>
import { reactive, ref, computed, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useUserDetailsService } from '@/services/account/user';
import { FwbAlert, FwbBadge, FwbButton, FwbInput, FwbModal, FwbSpinner } from 'flowbite-vue';

const service = reactive(useUserDetailsService());
const route = useRoute();
const router = useRouter();
const userId = route.params.id;

const showAdd = ref(false);
const groupId = ref('');
const toRemove = ref(null); // group awaiting confirmation
const saving = ref(false);
const actionError = ref('');

const formatDate = (value) => (value ? new Date(value).toLocaleString() : 'Never');

const details = computed(() => {
  const u = service.user;
  return [
    ['Username', u.username],
    ['Email', u.email || '—'],
    ['First name', u.first_name || '—'],
    ['Last name', u.last_name || '—'],
    ['Staff', u.is_staff ? 'Yes' : 'No'],
    ['Date joined', formatDate(u.date_joined)],
    ['Last login', formatDate(u.last_login)],
  ];
});

function openAdd() {
  groupId.value = '';
  actionError.value = '';
  showAdd.value = true;
}

function askRemove(group) {
  actionError.value = '';
  toRemove.value = group;
}

async function save(action, done) {
  if (saving.value) return;
  saving.value = true;
  actionError.value = '';
  try {
    await action();
    done();
  } catch (err) {
    actionError.value = err.response?.data?.detail || err.response?.data?.status || 'Something went wrong.';
  } finally {
    saving.value = false;
  }
}

function add() {
  const id = Number(groupId.value);
  if (!Number.isInteger(id) || id <= 0) {
    actionError.value = 'Enter a valid group ID.';
    return;
  }
  save(() => service.addGroup(userId, id), () => (showAdd.value = false));
}

const remove = () =>
  save(() => service.removeGroup(userId, toRemove.value.id), () => (toRemove.value = null));

onMounted(async () => {
  await service.fetchUser(userId);
  if (service.user) await service.fetchUserGroups(userId);
});
</script>

<template>
  <div class="space-y-6">
    <fwb-button color="alternative" size="sm" @click="router.back()">Back</fwb-button>

    <div v-if="service.loading" class="flex justify-center py-16">
      <fwb-spinner size="8" />
    </div>

    <fwb-alert v-else-if="service.error" type="danger">Unable to fetch this user.</fwb-alert>

    <template v-else-if="service.user">
      <div class="flex items-center gap-3">
        <h1 class="text-2xl font-semibold text-gray-900 dark:text-white">
          {{ [service.user.first_name, service.user.last_name].filter(Boolean).join(' ') || service.user.username }}
        </h1>
        <fwb-badge :type="service.user.is_active ? 'green' : 'red'">
          {{ service.user.is_active ? 'Active' : 'Inactive' }}
        </fwb-badge>
      </div>

      <section class="rounded-lg border border-gray-200 bg-white p-5 dark:border-gray-700 dark:bg-gray-800">
        <h2 class="mb-4 font-semibold text-gray-900 dark:text-white">Details</h2>
        <dl class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <div v-for="[label, value] in details" :key="label">
            <dt class="text-sm text-gray-500 dark:text-gray-400">{{ label }}</dt>
            <dd class="break-words text-gray-900 dark:text-white">{{ value }}</dd>
          </div>
        </dl>
      </section>

      <section class="rounded-lg border border-gray-200 bg-white p-5 dark:border-gray-700 dark:bg-gray-800">
        <div class="mb-3 flex items-center justify-between">
          <h2 class="font-semibold text-gray-900 dark:text-white">Groups ({{ service.groups.length }})</h2>
          <fwb-button size="sm" @click="openAdd">Add group</fwb-button>
        </div>

        <fwb-alert v-if="service.groupsError" type="danger">Unable to fetch groups.</fwb-alert>
        <p v-else-if="!service.groups.length" class="py-4 text-sm text-gray-500 dark:text-gray-400">
          This user isn’t in any group yet.
        </p>
        <ul v-else class="divide-y divide-gray-200 dark:divide-gray-700">
          <li v-for="group in service.groups" :key="group.id" class="flex items-center justify-between py-3">
            <span class="text-gray-900 dark:text-white">{{ group.name }}</span>
            <fwb-button size="xs" color="red" outline @click="askRemove(group)">Remove</fwb-button>
          </li>
        </ul>
      </section>
    </template>

    <fwb-modal v-if="showAdd" size="md" @close="showAdd = false">
      <template #header>
        <h3 class="text-lg font-semibold text-gray-900 dark:text-white">Add group</h3>
      </template>
      <template #body>
        <fwb-alert v-if="actionError" type="danger" class="mb-3">{{ actionError }}</fwb-alert>
        <form @submit.prevent="add">
          <fwb-input v-model="groupId" type="number" label="Group ID" placeholder="Enter the group ID" />
          <button type="submit" class="hidden">Add</button>
        </form>
      </template>
      <template #footer>
        <div class="flex justify-end gap-2">
          <fwb-button color="alternative" @click="showAdd = false">Cancel</fwb-button>
          <fwb-button :disabled="saving" @click="add">Add group</fwb-button>
        </div>
      </template>
    </fwb-modal>

    <fwb-modal v-if="toRemove" size="sm" @close="toRemove = null">
      <template #header>
        <h3 class="text-lg font-semibold text-gray-900 dark:text-white">Remove group</h3>
      </template>
      <template #body>
        <fwb-alert v-if="actionError" type="danger" class="mb-3">{{ actionError }}</fwb-alert>
        <p class="text-gray-600 dark:text-gray-300">Remove this user from “{{ toRemove.name }}”?</p>
      </template>
      <template #footer>
        <div class="flex justify-end gap-2">
          <fwb-button color="alternative" @click="toRemove = null">Cancel</fwb-button>
          <fwb-button color="red" :disabled="saving" @click="remove">Remove</fwb-button>
        </div>
      </template>
    </fwb-modal>
  </div>
</template>
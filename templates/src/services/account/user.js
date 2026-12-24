import { ref, computed } from 'vue';
import axios from 'axios';

const PAGE_SIZE = 10; // must match DRF PAGE_SIZE

export function useUserService() {
    const users = ref([]);
    const filter_id = ref('');
    const filter_username = ref('');
    const filter_first_name = ref('');
    const filter_last_name = ref('');
    const totalObject = ref(0);
    const currentPageNumber = ref(1);
    const loading = ref(false);
    const error = ref(false);

    const totalPages = computed(() => Math.max(1, Math.ceil(totalObject.value / PAGE_SIZE)));

    async function fetchUsers() {
        loading.value = true;
        error.value = false;

        try {
            const response = await axios.get('/api/User/', {
                params: {
                    // undefined values are left out of the query string
                    id: filter_id.value || undefined,
                    username__icontains: filter_username.value || undefined,
                    first_name__icontains: filter_first_name.value || undefined,
                    last_name__icontains: filter_last_name.value || undefined,
                    page: currentPageNumber.value,
                },
            });
            users.value = response.data.results;
            totalObject.value = response.data.count;
        } catch (err) {
            users.value = [];
            totalObject.value = 0;
            error.value = true;
        } finally {
            loading.value = false;
        }
    }

    return {
        users,
        filter_id,
        filter_username,
        filter_first_name,
        filter_last_name,
        totalObject,
        totalPages,
        currentPageNumber,
        pageSize: PAGE_SIZE,
        loading,
        error,
        fetchUsers,
    };
}
export function useUserDetailsService() {
    const user = ref(null);
    const groups = ref([]);
    const loading = ref(false);
    const error = ref(false);
    const groupsError = ref(false);

    async function fetchUser(id) {
        loading.value = true;
        error.value = false;
        try {
            const response = await axios.get(`/api/User/${id}/`);
            user.value = response.data;
        } catch (err) {
            user.value = null;
            error.value = true;
        } finally {
            loading.value = false;
        }
    }

    // no page-level loading here, so the page doesn't flash after add/remove
    async function fetchUserGroups(id) {
        groupsError.value = false;
        try {
            const response = await axios.get(`/api/User/${id}/listGroups/`);
            groups.value = response.data.groups;
        } catch (err) {
            groupsError.value = true;
        }
    }

    async function addGroup(userId, groupId) {
        await axios.post(`/api/User/${userId}/assignGroup/`, { group_id: groupId });
        await fetchUserGroups(userId);
    }

    async function removeGroup(userId, groupId) {
        // axios sends a DELETE body through `data`
        await axios.delete(`/api/User/${userId}/removeGroup/`, { data: { group_id: groupId } });
        await fetchUserGroups(userId);
    }

    return {
        user, groups, loading, error, groupsError,
        fetchUser, fetchUserGroups, addGroup, removeGroup,
    };
}
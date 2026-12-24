import {ref } from 'vue';
import { useRoute } from 'vue-router';
import axios from 'axios';

export default function useLoginService(){
    const username = ref('');
    const password = ref('');
    const loading = ref(false);
    const error = ref(false);
    const route = useRoute();

    async function login() {
        loading.value = true;
        error.value = false;
        try {
            await axios.post('/api/Login', {
                username: username.value,
                password: password.value
            });
            const next = route.query.next || '/app';
            window.location.href = next;
            
        } catch (err) {
            error.value = true;
            // throw err;
        } finally {
            loading.value = false;
        }
    }

    return {
        username,
        password,
        loading,
        error,
        login
    }
}
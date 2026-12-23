import {ref } from 'vue';
import axios from 'axios';

export default function useLoginService(){
    const username = ref('');
    const password = ref('');
    const loading = ref(false);
    const error = ref(false);

    async function login() {
        loading.value = true;
        error.value = false;
        try {
            const response = await axios.post('/api/Login', {
                username: username.value,
                password: password.value
            });
            return response.data;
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
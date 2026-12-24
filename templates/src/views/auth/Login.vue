<script setup>
import { reactive } from 'vue';
import { FwbCard, FwbInput, FwbButton, FwbAlert } from "flowbite-vue";
import useLoginService from "@/services/auth/login";
const useloginservice = reactive(useLoginService());

</script>
<template>
    <div class="h-screen w-screen flex items-center justify-center">
        <FwbCard class="max-w-md min-w-md">
            <!-- <LogoSVG /> -->
            <form class="flex flex-col gap-4 px-5 py-20" @submit.prevent="useloginservice.login()">
                <fwb-alert type="danger" v-if="useloginservice.error" class="text-center">
                Login failed. Please check your credentials.
            </fwb-alert>
                <FwbInput label="Username" type="text" placeholder="Enter your username"
                    v-model="useloginservice.username" />
                <FwbInput label="Password" type="password" placeholder="Enter your password"
                    v-model="useloginservice.password" />
                <a href="#" class="text-blue-500 hover:underline w-full text-end cursor-pointer text-sm">Forget
                    Password</a>
                <FwbButton variant="primary" type="submit" class="w-full" :disabled="useloginservice.loading"
                    :loading="useloginservice.loading">Login</FwbButton>
            </form>
        </FwbCard>
    </div>
</template>
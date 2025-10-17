<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$lib/api';
	import { clear_token } from '$lib/auth';
	let me: { user_id: number; email: string; full_name: string; role: string } | null = null;
	let error = '';

	onMount(async () => {
		try {
			me = await api('/auth/me');
		} catch {
			error = 'not signed in';
		}
	});

	function signout() {
		clear_token();
		window.location.href = '/signin';
	}
</script>

{#if error}
	<p class="text-red-600">{error}</p>
{:else if !me}
	<p>Loading…</p>
{:else}
	<div class="bg-white rounded-2xl shadow p-6">
		<div class="flex items-center justify-between mb-4">
			<h1 class="text-xl font-semibold">Profile</h1>
			<button class="text-sm underline" on:click={signout}>Sign out</button>
		</div>
		<div class="space-y-2 text-sm">
			<div><span class="font-medium">Email:</span> {me.email}</div>
			<div><span class="font-medium">Name:</span> {me.full_name}</div>
			<div><span class="font-medium">Role:</span> {me.role}</div>
		</div>
	</div>
{/if}

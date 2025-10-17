<script lang="ts">
	import { api } from '$lib/api';
	import { save_token, clear_token } from '$lib/auth';
	let email = '';
	let password = '';
	let error = '';

	async function submit() {
		error = '';
		// clear any stale token before logging in
		clear_token();
		try {
			const { access_token } = await api<{ access_token: string; token_type: string }>(
				'/auth/login',
				{ method: 'POST', body: JSON.stringify({ email, password }) }
			);
			save_token(access_token);

			// verify right away
			await api('/auth/me');
			window.location.href = '/me';
		} catch (e: any) {
			// render just the message (e.g. "invalid token" or "invalid email or password")
			error = e?.message ?? 'sign in failed';
		}
	}
</script>

<div class="mx-auto max-w-sm bg-white rounded-2xl shadow p-6">
	<h1 class="text-xl font-semibold mb-4">Sign in</h1>
	{#if error}<p class="text-red-600 text-sm mb-3">{error}</p>{/if}

	<label class="block text-sm mb-1" for="email">Email</label>
	<input
		id="email"
		class="w-full border rounded-lg px-3 py-2 mb-3"
		bind:value={email}
		autocomplete="email"
	/>

	<label class="block text-sm mb-1" for="password">Password</label>
	<input
		id="password"
		class="w-full border rounded-lg px-3 py-2 mb-4"
		type="password"
		bind:value={password}
		autocomplete="current-password"
	/>

	<button class="w-full rounded-xl bg-black text-white py-2" on:click|preventDefault={submit}
		>Sign in</button
	>
</div>

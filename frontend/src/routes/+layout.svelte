<script lang="ts">
	import '../app.css';
</script>

<div class="min-h-screen bg-gray-50 text-gray-900">
	<header class="border-b bg-white">
		<div class="mx-auto max-w-6xl px-4 py-3 flex items-center justify-between">
			<a href="/" class="font-semibold">OfficeFlow</a>
			<nav class="flex gap-4 text-sm">
				<a href="/signin" class="hover:underline">Sign in</a>
				<a href="/me" class="hover:underline">Profile</a>
			</nav>
		</div>
	</header>
	<main class="mx-auto max-w-6xl px-4 py-6">
		<slot />
	</main>
</div>

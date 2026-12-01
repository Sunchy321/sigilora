<script setup lang="ts">
import magicJson from '~/data/magic.json'
import lorcanaJson from '~/data/lorcana.json'
import riftboundJson from '~/data/riftbound.json'
import pokemonJson from '~/data/pokemon.json'
import fabJson from '~/data/fab.json'

const { t } = useI18n()
const manifests = [magicJson, lorcanaJson, riftboundJson, pokemonJson, fabJson]

useHead({ title: () => t('hero.title') })
</script>

<template>
  <div class="container mx-auto px-4 py-16">
    <section class="mx-auto max-w-2xl text-center">
      <h1 class="text-4xl font-bold">{{ $t('hero.title') }}</h1>
      <p class="mt-4 text-lg text-muted">{{ $t('hero.subtitle') }}</p>
      <div class="mt-8 flex justify-center gap-3">
        <UButton to="/docs/guide/install" size="lg">{{ $t('hero.cta') }}</UButton>
        <UButton to="/game" size="lg" variant="soft">{{ $t('nav.games') }}</UButton>
      </div>
    </section>

    <section class="mx-auto mt-16 max-w-2xl">
      <h2 class="mb-4 text-xl font-semibold">{{ $t('nav.games') }}</h2>
      <div class="flex flex-col gap-3">
        <NuxtLink
          v-for="manifest in manifests"
          :key="manifest.game"
          :to="`/game/${manifest.game}`"
          class="flex items-center justify-between rounded-xl border border-default bg-elevated p-4 transition hover:border-primary"
        >
          <span class="text-lg font-medium">{{ $t(`game-name.${manifest.game}`) }}</span>
          <UBadge>{{ manifest['font-version'] }}</UBadge>
        </NuxtLink>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
defineOptions({ name: 'SymbolText' })

const props = defineProps<{
  text: string
  family?: string
  activeStyle?: string
  hasInverted?: boolean
  pokemonDlig?: boolean
}>()

const parts = computed(() => splitSymbolText(props.text, props.pokemonDlig))
</script>

<template>
  <span>
    <template v-for="(part, i) in parts" :key="i">
      <span
        v-if="part.feature"
        :style="{ fontFamily: `'${family ?? 'Sigilora Magic'}'` }"
        class="whitespace-nowrap"
        :class="part.feature === 'dlig' ? 'normal-case' : 'inline-block leading-none'"
        :data-sigilora-style="activeStyle"
        :data-sigilora-invertable="hasInverted || undefined"
        :data-sigilora-dlig="part.feature === 'dlig' || undefined"
      >{{ part.text }}</span>
      <template v-else>{{ part.text }}</template>
    </template>
  </span>
</template>

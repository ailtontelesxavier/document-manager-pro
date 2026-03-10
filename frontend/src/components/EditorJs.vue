<template>
  <div :id="holderId" class="card" style="min-height: 360px"></div>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import EditorJS from '@editorjs/editorjs'
import Header from '@editorjs/header'
import List from '@editorjs/list'

const props = defineProps({
  modelValue: {
    type: Object,
    default: () => ({ time: Date.now(), blocks: [], version: '2.31.0' }),
  },
})
const emit = defineEmits(['update:modelValue'])

const holderId = `editor-${Math.random().toString(36).slice(2)}`
const editor = ref(null)
let syncing = false

onMounted(() => {
  editor.value = new EditorJS({
    holder: holderId,
    autofocus: true,
    data: props.modelValue,
    tools: { header: Header, list: List },
    async onChange() {
      if (!editor.value) return
      const output = await editor.value.save()
      emit('update:modelValue', output)
    },
  })
})

watch(() => props.modelValue, async (value) => {
  if (!editor.value || syncing) return
  try {
    syncing = true
    await editor.value.isReady
    await editor.value.render(value || { blocks: [] })
  } finally {
    syncing = false
  }
}, { deep: true })

onBeforeUnmount(async () => {
  if (editor.value?.destroy) await editor.value.destroy()
})
</script>

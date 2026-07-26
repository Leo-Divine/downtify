<template>
  <div class="min-h-screen">
    <Navbar />
    <Settings />
    <AlbumTrackList 
      :data="sm.results.value"
      :error="sm.error.value"
      @download="(song, albumId) => dm.queue(song, albumId)"
      @downloadAlbum="(songs, albumId) => { for(const song of songs) { dm.queue(song, albumId) } }"
    />
  </div>
</template>

<script setup>
import { onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'

import { useAlbumSearchManager } from '../model/album'
import { useDownloadManager } from '../model/download'

import Navbar from '/src/components/Navbar.vue'
import Settings from '/src/components/Settings.vue'
import AlbumTrackList from '/src/components/AlbumTrackList.vue'

onMounted(() => window.scroll(0, 0))

const route = useRoute()
const sm = useAlbumSearchManager()
const dm = useDownloadManager()

watch(
  () => route.params.query,
  () => {
    if (route.params.query) sm.searchFor(route.params.query)
  },
  { deep: true }
)

sm.searchFor(route.params.query)
</script>
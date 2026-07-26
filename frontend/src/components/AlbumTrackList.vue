<template>
  <div class="mx-auto max-w-4xl px-4 py-8 sm:px-6">
    <!-- Error -->
    <div
      v-if="props.error"
      class="surface rounded-2xl p-4 mb-4 flex gap-3 items-center text-sm text-error"
    >
      <Icon icon="clarity:exclamation-circle-line" class="h-5 w-5 shrink-0" />
      <span>
        {{
          sm.errorValue.value
            ? t('search.errorWithDetail', { detail: sm.errorValue.value })
            : t('search.error')
        }}
      </span>
    </div>

    <!-- Loading skeleton -->
    <div v-if="sm.isSearching.value" class="space-y-3">
      <div v-for="n in 5" :key="n" class="skeleton h-24 rounded-2xl" />
    </div>

    <!-- Empty state -->
    <div
      v-else-if="!props.data"
      class="surface rounded-2xl p-12 flex flex-col items-center text-center"
    >
      <Icon
        icon="clarity:search-line"
        class="h-12 w-12 text-base-content/20 mb-4"
      />
      <p class="text-base-content/50 text-sm">{{ t('search.empty') }}</p>
      <p class="text-base-content/40 text-xs mt-1">
        {{ t('search.emptyHint') }}
      </p>
    </div>

    <!-- Results -->
    <div v-else class="">
      <div class="surface rounded-2xl relative flex gap-4 p-3 mb-3 sm:p-4">
        <!-- Cover -->
        <div class="track-cover w-32 md:w-56">
          <img
            v-if="props.data.cover_url"
            :src="props.data.cover_url"
            :alt="props.data.name"
            class="h-full w-full object-cover"
            loading="lazy"
          />
          <div
            v-else
            class="h-full w-full flex items-center justify-center text-base-content/30"
          >
            <Icon icon="clarity:music-note-line" class="h-6 w-6" />
          </div>
        </div>

        <!-- Info -->
        <div class="flex flex-col justify-between truncate">
          <div class="w-full">
            <h1 class="font-semibold text-xl truncate md:text-2x1">{{ props.data.name }}</h1>
            <h2 class="font-semibold text-lg truncate md:text-xl">{{ props.data.album_artist }}</h2>
            <span class="truncate text-md">{{ props.data.track_count }} songs - </span>
            <span class="truncate text-md">{{ props.data.year }}</span>
          </div>
          <div class="flex gap-3 items-center">
            <a
              v-if="props.data.url"
              class="icon-btn"
              :href="props.data.url"
              target="_blank"
              rel="noopener"
              :title="t('search.openOnSpotify')"
            >
              <Icon icon="clarity:music-note-line" class="h-6 w-6" />
            </a>
            <button
              class="icon-btn text-primary hover:bg-primary/10"
              @click="downloadAlbum(props.data.tracks, props.data.browse_id)"
              :title="t('search.download')"
            >
              <Icon icon="clarity:download-line" class="h-7 w-7" />
            </button>
          </div>
        </div>

      </div>
      <ul>
        <li
          v-for="(song, index) in props.data.tracks"
          :key="song.song_id || index"
          :class="{ 'surface': true, 'track-card': true, 'rounded-none': true, 'rounded-b-2xl': song.track_number == props.data.track_count, 'rounded-t-2xl': song.track_number == 1 }"
        >
          <!-- Track No. -->
          <div>
            <span class="font-bold truncate">{{ song.track_number }}.</span>
          </div>

          <!-- Info -->
          <div class="flex-1 min-w-0">
            <div class="flex items-center gap-2 mb-0.5">
              <span class="font-semibold truncate">{{ song.name }}</span>
              <span v-if="song.explicit" class="badge-error-soft shrink-0"
                >E</span
              >
            </div>
            <p v-if="song.artists.length >= 2" class="text-xs text-base-content/70 truncate">
              {{ artistsOf(song) }}
            </p>
          </div>

          <!-- Actions -->
          <div class="flex items-center gap-1 shrink-0">
            <a
              v-if="song.url"
              class="icon-btn"
              :href="song.url"
              target="_blank"
              rel="noopener"
              :title="t('search.openOnSpotify')"
            >
              <Icon icon="clarity:music-note-line" class="h-4 w-4" />
            </a>

            <button
              v-if="downloadState(song) === 'queued'"
              class="icon-btn text-primary cursor-default"
              :title="t('search.inQueue')"
              disabled
            >
              <Icon icon="clarity:check-circle-line" class="h-5 w-5" />
            </button>
            <button
              v-else
              class="icon-btn text-primary hover:bg-primary/10"
              @click="download(song, props.data.browse_id)"
              :title="t('search.download')"
            >
              <Icon icon="clarity:download-line" class="h-5 w-5" />
            </button>
          </div>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { Icon } from '@iconify/vue'

import { useAlbumSearchManager } from '../model/album'
import { useProgressTracker, useDownloadManager } from '../model/download'
import { useI18n } from '../i18n'
import router from '/src/router'

const props = defineProps(['data', 'error'])
const emit = defineEmits(['download'])

const sm = useAlbumSearchManager()
const pt = useProgressTracker()
const dm = useDownloadManager()
const { t } = useI18n()

watch(
  () => props.data
)

function artistsOf(song) {
  if (Array.isArray(song.artists) && song.artists.length) {
    return song.artists.join(', ')
  }
  return song.artist || t('common.unknownArtist')
}

function downloadState(song) {
  const item = pt.getBySong(song)
  if (!item) return 'idle'
  if (item.isErrored()) return 'error'
  if (item.isDownloaded()) return 'queued'
  return 'queued'
}

function download(song, albumId) {
  emit('download', song, albumId)
}
function downloadAlbum(songs, albumId) {
  songs = JSON.parse(JSON.stringify(props.data.tracks));
  emit('downloadAlbum', songs, albumId)
}
</script>
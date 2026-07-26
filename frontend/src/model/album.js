import { ref } from 'vue'
import API from '/src/model/api'

const searchTerm = ref('')
const results = ref()
const isSearching = ref(false)
const error = ref(false)
const errorValue = ref('')

function useAlbumSearchManager() {
  function searchFor(query) {
    console.log('Searching for Album')
    results.value = []
    isSearching.value = true
    searchTerm.value = query
    error.value = false
    errorValue.value = ''
    API.searchAlbum(query)
      .then((res) => {
        console.log('Received Album Data:', res.data)
        if (res.status === 200) {
          results.value = res.data
          isSearching.value = false
        } else {
          console.error('Error Searching:', res)
          isSearching.value = false
          error.value = true
          errorValue.value = res.toString()
        }
      })
      .catch((err) => {
        console.error('Other Error Searching:', err.message)
        isSearching.value = false
        error.value = true
        errorValue.value = err.message
      })
  }

  return {
    searchTerm,
    isSearching,
    results,
    error,
    errorValue,
    searchFor,
  }
}

export { useAlbumSearchManager }
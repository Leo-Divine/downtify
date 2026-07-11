import API from '/src/model/api'
import router from '/src/router'

export function useAuth() {
  return {
    logout
  }
}

export function logout() {
  API.logout(localStorage.getItem('jf_access_token'))
    .then((res) => {
      localStorage.removeItem('jf_access_token');
      localStorage.removeItem('user_id');
      router.push({ name: 'Login' });
    })
    .catch((err) => {
      console.log(`There was an error logging out: ${err.message}`)
    })
}
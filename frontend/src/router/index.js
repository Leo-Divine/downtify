import { createWebHistory, createRouter } from 'vue-router'
import Home from '/src/views/Front.vue'
import Search from '/src/views/Search.vue'
import Download from '/src/views/Download.vue'
import List from '/src/views/Downloads.vue'
import Monitor from '/src/views/Monitor.vue'
import Player from '/src/views/Player.vue'
import Login from '/src/views/Login.vue'
import Album from '/src/views/Album.vue'
import config from '/src/config'
import API from '/src/model/api'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
  },
  {
    path: '/search/:query',
    name: 'Search',
    component: Search,
  },
  {
    path: '/album/:query',
    name: 'Album',
    component: Album,
  },
  {
    path: '/download',
    name: 'Download',
    component: Download,
  },
  {
    path: '/list',
    name: 'List',
    component: List,
  },
  {
    path: '/monitor',
    name: 'Monitor',
    component: Monitor,
  },
  {
    path: '/player',
    name: 'Player',
    component: Player,
  },
  {
    path: '/login',
    name: 'Login',
    component: Login,
  },
]

const router = createRouter({
  history: createWebHistory(config.BASEURL),
  routes,
})

router.beforeEach((to, from) => {
  if(localStorage.getItem('jf_access_token') == null && to.path != '/login') {
    router.push({ name: 'Login' })
    return
  }

  API.validateLogin(localStorage.getItem('jf_access_token')).then((res) => {
    if(!res.data.success) {
      localStorage.removeItem('jf_access_token')
      localStorage.removeItem('user_id')
      router.push({ name: 'Login' })
    }
  })
})

export default router

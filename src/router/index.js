import { createRouter, createWebHistory } from 'vue-router'
import { auth } from '../firebase'
import { onAuthStateChanged } from 'firebase/auth'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/auth/Signin.vue'),
    meta: { requiresGuest: true }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/auth/Signup.vue'),
    meta: { requiresGuest: true }
  },
  {
    path: '/quiz-session',
    name: 'QuizSession',
    component: () => import('../views/QuizSession.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/quiz-result',
    name: 'QuizResult',
    component: () => import('../views/QuizResult.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/error-review',
    name: 'ErrorReview',
    component: () => import('../views/ErrorReview.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/post/:id',
    name: 'PostDetail',
    component: () => import('../views/community/PostDetail.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/create-post',
    name: 'CreatePost',
    component: () => import('../views/community/CreatePost.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/theory/:id',
    name: 'TheoryChapter',
    component: () => import('../views/TheoryChapter.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/calendar',
    name: 'Calendar',
    component: () => import('../views/Calendar.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/',
    component: () => import('../layouts/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'Home',
        component: () => import('../views/Home.vue')
      },
      {
        path: 'theory',
        name: 'Theory',
        component: () => import('../views/Theory.vue')
      },
      {
        path: 'exam',
        name: 'Exam',
        component: () => import('../views/Exam.vue')
      },
      {
        path: 'community',
        name: 'Community',
        component: () => import('../views/CommunityFeed.vue')
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('../views/Profile.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

// Authentication Guard
let isAuthReady = false

router.beforeEach(async (to, from, next) => {
  const requiresAuth = to.matched.some(record => record.meta.requiresAuth)
  const requiresGuest = to.matched.some(record => record.meta.requiresGuest)

  if (!isAuthReady) {
    await new Promise(resolve => {
      const unsubscribe = onAuthStateChanged(auth, () => {
        resolve()
        unsubscribe()
      })
    })
    isAuthReady = true
  }

  const user = auth.currentUser

  if (requiresAuth && !user) {
    next('/login')
  } else if (requiresGuest && user) {
    next('/')
  } else {
    next()
  }
})

export default router

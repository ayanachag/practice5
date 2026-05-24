<template>
  <div class="page">
    <header class="header">
      <h1>Мой блог</h1>
      <p>Здесь я пишу про учёбу и всё подряд</p>
      <nav>
        <a href="/">Главная</a>
        <a href="#">Обо мне</a>
        <a href="#">Контакты</a>
      </nav>
    </header>

    <main class="main">
      <post-list :posts="posts" />
    </main>

    <footer class="footer">
      <p>© 2026 Мой блог. Задание 5.</p>
      <p>Почта: ayana.chagdurova127july@gmail.com</p>
    </footer>
  </div>
</template>

<script>
import PostList from './components/PostList.vue'
import axios from 'axios'

export default {
  name: 'App',
  components: {
    PostList,
  },
  data() {
    return {
      posts: [],
    }
  },
  created() {
    this.fetchPosts()
  },
  methods: {
    async fetchPosts() {
      try {
        const response = await axios.get('/api/posts')
        this.posts = response.data
      } catch (error) {
        console.log(error)
      }
    },
  },
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: Georgia, 'Times New Roman', serif;
  background-color: #f5f5f5;
  color: #333;
}

.page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.header {
  background-color: #4a6fa5;
  color: white;
  text-align: center;
  padding: 25px 15px;
}

.header h1 {
  font-size: 32px;
  margin-bottom: 8px;
}

.header p {
  font-size: 14px;
  margin-bottom: 15px;
  opacity: 0.9;
}

.header nav a {
  color: white;
  margin: 0 12px;
  text-decoration: none;
  font-size: 15px;
}

.header nav a:hover {
  text-decoration: underline;
}

.main {
  flex: 1;
  max-width: 800px;
  width: 100%;
  margin: 0 auto;
  padding: 25px 15px;
}

.footer {
  background-color: #333;
  color: #ccc;
  text-align: center;
  padding: 20px 15px;
  font-size: 13px;
}

.footer p {
  margin: 5px 0;
}
</style>

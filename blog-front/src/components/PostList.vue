<template>
  <div>
    <h2 class="page-title">Последние записи</h2>
    <div class="post-list">
    <post-item
      v-for="post in posts"
      :key="post.id"
      :post="post"
    />
    </div>
  </div>
</template>

<script>
import PostItem from './PostItem.vue'

export default {
  components: {
    PostItem,
  },
  props: {
    posts: Array,
  },
}
</script>

<style scoped>
.page-title {
  font-size: 22px;
  margin-bottom: 20px;
  color: #4a6fa5;
  border-bottom: 2px solid #4a6fa5;
  padding-bottom: 8px;
}

.post-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}
</style>

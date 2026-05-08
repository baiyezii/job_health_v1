<template>
  <div class="container">
    <h2>求职健康平衡多Agent系统</h2>
    <p class="lead">
      后端由 <strong>LangGraph</strong> 串联多个节点（调度 → 规划/健康 → 监督 → 复盘）。这里按<strong>节点产出</strong>展示，而不是只贴一整段「聊天式」合并文本，才能看出与单轮 Chat 的差别。
    </p>

    <el-input
      v-model="userInput"
      type="textarea"
      :rows="4"
      placeholder="输入你的需求：我要面试AI大模型岗，每天学习4小时，作息不规律"
    />

    <el-button type="primary" @click="runAgent" :loading="loading" style="margin-top:10px">
      执行多智能体
    </el-button>

    <el-alert
      v-if="errorMsg"
      type="error"
      :title="errorMsg"
      show-icon
      class="mt"
      :closable="false"
    />

    <template v-if="runData">
      <section class="mt pipeline">
        <h3>图执行路径（与后端节点对应）</h3>
        <p class="hint">
          意图类型：<el-tag type="info">{{ taskTypeLabel }}</el-tag>
          <span v-if="runData.task_type === 'both'" class="sub-hint">并行分支：求职规划与身心健康同时跑，再汇入监督节点。</span>
        </p>
        <el-steps :active="pipelineActive" finish-status="success" align-center>
          <el-step title="Controller" description="意图分类 / 路由" />
          <el-step title="Job / Health" description="领域 Agent（可并行）" />
          <el-step title="Monitor" description="进度结构汇总" />
          <el-step title="Review" description="复盘 + 写库" />
        </el-steps>
      </section>

      <el-row :gutter="16" class="mt">
        <el-col :xs="24" :md="12">
          <el-card shadow="hover" header="📋 Job Plan（求职规划节点）">
            <div class="body-text">{{ runData.job_plan || '（本路由未生成或为空）' }}</div>
          </el-card>
        </el-col>
        <el-col :xs="24" :md="12">
          <el-card shadow="hover" header="💚 Health（身心健康节点）">
            <div class="body-text">{{ runData.health_suggest || '（本路由未生成或为空）' }}</div>
          </el-card>
        </el-col>
      </el-row>

      <el-card class="mt" shadow="hover" header="👀 Monitor（监督节点 · 结构化状态）">
        <el-descriptions :column="1" border size="small">
          <el-descriptions-item
            v-for="(val, key) in progressEntries"
            :key="key"
            :label="String(key)"
          >
            {{ val }}
          </el-descriptions-item>
        </el-descriptions>
        <p v-if="!progressEntries.length" class="hint">暂无 progress_status</p>
      </el-card>

      <el-card class="mt" shadow="hover" header="🔁 Review（复盘节点 · 独立产出）">
        <div class="body-text">{{ runData.today_reflection || runData.optimize_suggestion || '（空）' }}</div>
      </el-card>

      <el-collapse class="mt">
        <el-collapse-item title="完整合并报告（Markdown 原文，与上方各块同源）" name="full">
          <pre class="content">{{ runData.final_report }}</pre>
        </el-collapse-item>
      </el-collapse>
    </template>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

const userInput = ref('')
const loading = ref(false)
const runData = ref(null)
const errorMsg = ref('')

const taskTypeLabel = computed(() => {
  const m = { job: '仅求职', health: '仅健康', both: '求职+健康（并行后汇合）', review: '直达复盘' }
  const t = runData.value?.task_type
  return m[t] || t || '—'
})

const pipelineActive = computed(() => {
  if (!runData.value) return 0
  return 4
})

const progressEntries = computed(() => {
  const p = runData.value?.progress_status
  if (!p || typeof p !== 'object') return []
  return Object.entries(p)
})

const runAgent = async () => {
  loading.value = true
  errorMsg.value = ''
  runData.value = null
  try {
    const res = await axios.post(`${API_BASE}/api/v1/agent/run`, null, {
      params: {
        user_id: 'test_user',
        user_input: userInput.value
      }
    })
    runData.value = res.data.data
  } catch (err) {
    errorMsg.value = '请求失败：请确认后端已启动（默认 ' + API_BASE + '）且 CORS 允许当前页源。'
    console.error(err)
  }
  loading.value = false
}
</script>

<style>
.container {
  max-width: 960px;
  margin: 40px auto;
  padding: 20px;
}
.lead {
  color: #606266;
  font-size: 14px;
  line-height: 1.6;
  margin-bottom: 16px;
}
.mt {
  margin-top: 20px;
}
.hint {
  font-size: 13px;
  color: #909399;
  margin: 8px 0 16px;
}
.sub-hint {
  margin-left: 8px;
}
.pipeline h3 {
  margin: 0 0 8px;
  font-size: 16px;
}
.body-text {
  white-space: pre-wrap;
  font-size: 14px;
  line-height: 1.55;
  color: #303133;
}
.content {
  white-space: pre-wrap;
  margin: 0;
  font-size: 13px;
  line-height: 1.5;
}
</style>
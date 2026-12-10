<div class="dpr-home-notice-card dpr-home-panel">
  <div class="dpr-home-notice-header dpr-home-panel-header">
    <h3 class="dpr-home-notice-title">公告与更新</h3>
    <a class="dpr-home-notice-tutorial" href="#/tutorial/README">使用教程 <span aria-hidden="true">›</span></a>
  </div>
  <div class="dpr-home-notice-entry">
    <time class="dpr-home-notice-date" datetime="2026-11-12">11.12</time>
    <div>
      <strong class="dpr-home-notice-entry-title">设置向导支持多厂商 LLM API</strong>
      <span class="dpr-home-notice-entry-summary">配置页不再写死 DeepSeek：可从 DeepSeek、GLM Coding 套餐、智谱开放平台、Kimi For Coding、Kimi 开放平台、硅基流动等预设中选择，或填任意 OpenAI 兼容端点；切换厂商自动联动端点与模型建议，已有配置自动识别。CI 字段名不变，工作流零改动。</span>
    </div>
  </div>
  <div class="dpr-home-notice-entry">
    <time class="dpr-home-notice-date" datetime="2026-10-05">10.05</time>
    <div>
      <strong class="dpr-home-notice-entry-title">medRxiv 自动更新已恢复</strong>
      <span class="dpr-home-notice-entry-summary">修复超长摘要导致的向量生成失败，维护任务现会限制单条 embedding 文本长度并分片写入。受影响范围已重新同步，公开读取、关键词检索与语义检索均已验证。</span>
    </div>
  </div>
  <div class="dpr-home-notice-entry">
    <time class="dpr-home-notice-date" datetime="2026-09-16">09.16</time>
    <div>
      <strong class="dpr-home-notice-entry-title">日报跨日重复推荐已修复</strong>
      <span class="dpr-home-notice-entry-summary">历史推荐现按原始召回标签与 arXiv 论文标识去重，暂停词条不再参与评分；同一专题次日不会重复推荐相同论文。已有历史页面保留，不自动删除。</span>
    </div>
  </div>
  <div class="dpr-home-site-stats" data-dpr-site-stats hidden aria-live="polite">
    <span>今天有 <strong class="dpr-home-site-stat-value" data-dpr-daily-readers>--</strong> 人在看论文</span>
    <span class="dpr-home-site-stat-separator" aria-hidden="true">·</span>
    <span>昨天有 <strong class="dpr-home-site-stat-value" data-dpr-yesterday-readers>--</strong> 人在看论文</span>
    <span class="dpr-home-site-stat-separator" aria-hidden="true">·</span>
    <span>已有 <strong class="dpr-home-site-stat-value" data-dpr-fork-count>--</strong> 人加入 Daily Paper Reader</span>
    <span class="dpr-home-history">
      <button type="button" class="dpr-home-history-trigger" data-dpr-history-trigger aria-label="查看最近 14 天阅读趋势"><span aria-hidden="true">🔍</span></button>
      <span class="dpr-home-history-popover" data-dpr-history-popover role="tooltip">
        <span class="dpr-home-history-header">近 14 天阅读趋势</span>
        <span class="dpr-home-history-meta">
          <span data-dpr-history-range>--</span>
          <span>峰值 <strong data-dpr-history-peak>--</strong></span>
        </span>
        <span class="dpr-home-history-chart" data-dpr-history-chart></span>
      </span>
    </span>
  </div>
</div>

<div class="dpr-home-dashboard-grid">
<section class="dpr-home-dashboard-card dpr-home-report-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">2026-12-01 ~ 2026-12-10</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 9 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>5</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>4</dd></div>
  </dl>
  <p class="dpr-home-dashboard-body">最近更新：2026-12-10 18:45:15 UTC<br>状态：成功</p>
</section>
<section class="dpr-home-dashboard-card dpr-home-brief-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">合并后生成</span>
      <h3 class="dpr-home-dashboard-title">今日简报</h3>
    </div>
    <strong class="dpr-home-dashboard-count">AI</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<p>12月1日至10日共筛出9篇文献（精读5篇、速读4篇），重点聚焦小模型预测扰动响应与因果表征学习两条主线。</p>
<p>最值得看的是满分10.0的《A Small-Model Approach to Zero-Shot Perturbation Response Prediction》，它用轻量模型做零样本扰动响应预测；另一篇9.0的《CrispyDrug》则尝试用因果框架统一基因与化学扰动的共享表征，两篇都指向“小模型+因果”这一高效路线。</p>
<p>普通读者可先读这两篇的摘要与图示理解思路，再按需翻阅速读里的单细胞先导编辑与空间细胞嵌入工作，判断是否与自己的数据场景相关。</p>
  </div>
</section>
<section class="dpr-home-dashboard-card dpr-home-deep-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">今日累计</span>
      <h3 class="dpr-home-dashboard-title">精读推荐</h3>
    </div>
    <strong class="dpr-home-dashboard-count">5 篇</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="A Small-Model Approach to Zero-Shot Perturbation Response Prediction">A Small-Model Approach to Zero-Shot Perturbation Response Prediction</span></li><li><span class="dpr-home-dashboard-paper-title" title="CrispyDrug: A Causal Framework for Learning Shared Representations of Genetic and Chemical Perturbations">CrispyDrug: A Causal Framework for Learning Shared Representations of Genetic and Chemical Perturbations</span></li><li><span class="dpr-home-dashboard-paper-title" title="Uncertainty-Aware Heterogeneous Graph Learning for Spatial Transcriptomics Prediction from Histology">Uncertainty-Aware Heterogeneous Graph Learning for Spatial Transcriptomics Prediction from Histology</span></li></ul>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">virtual-cell <strong>4</strong></span><span class="dpr-home-dashboard-tag">spatial-gene <strong>1</strong></span></div>
</section>
<section class="dpr-home-dashboard-card dpr-home-skim-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">今日累计</span>
      <h3 class="dpr-home-dashboard-title">速读推荐</h3>
    </div>
    <strong class="dpr-home-dashboard-count">4 篇</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Single-cell prime editing for high-resolution phenotyping of variant effects">Single-cell prime editing for high-resolution phenotyping of variant effects</span></li><li><span class="dpr-home-dashboard-paper-title" title="SpatialCell-JEPA: do pathology foundation-model cell embeddings already encode neighborhood context?">SpatialCell-JEPA: do pathology foundation-model cell embeddings already encode neighborhood context?</span></li><li><span class="dpr-home-dashboard-paper-title" title="A Generative Model for Synthesizing Single-Cell Proteomic Datasets for Dynamic Modeling of Cell Signaling Pathways">A Generative Model for Synthesizing Single-Cell Proteomic Datasets for Dynamic Modeling of Cell Signaling Pathways</span></li></ul>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">virtual-cell <strong>3</strong></span><span class="dpr-home-dashboard-tag">spatial-gene <strong>1</strong></span></div>
</section>
</div>

<div class="dpr-home-promo-card dpr-home-panel">
  <div class="dpr-home-panel-header">
    <h3 class="dpr-home-promo-title">社区与支持</h3>
  </div>
  <p class="dpr-home-promo-copy">欢迎通过 Star、Fork、Issue 或 PR 一起完善 Daily Paper Reader。</p>
  <div class="dpr-home-promo-meta">
    <span>QQ群 <strong>583867967</strong></span>
    <span class="dpr-home-promo-separator" aria-hidden="true">·</span>
    <span>已有 <strong>1,491</strong> 人参与交流</span>
  </div>
</div>

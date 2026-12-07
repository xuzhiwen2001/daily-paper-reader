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
      <span class="dpr-home-dashboard-kicker">2026-11-28 ~ 2026-12-07</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 8 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>4</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>4</dd></div>
  </dl>
  <p class="dpr-home-dashboard-body">最近更新：2026-12-07 18:44:42 UTC<br>状态：成功</p>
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
<p>本期共筛选 8 篇文献，精读 4 篇、速读 4 篇，重点集中在组学基础模型与虚拟联合治疗两个方向。</p>
<p>最值得看的是两篇 9.0 分工作：H2O 用基础模型把组织病理学与空间多组学连接起来；ScPertComb 用虚拟联合治疗模型把药物基因组筛选与患者单细胞生态对接。</p>
<p>普通读者可以先从 H2O 入手，理解“一张病理切片如何映射到分子层面”，再顺着 ScPertComb 思考这对临床用药组合的启发。</p>
  </div>
</section>
<section class="dpr-home-dashboard-card dpr-home-deep-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">今日累计</span>
      <h3 class="dpr-home-dashboard-title">精读推荐</h3>
    </div>
    <strong class="dpr-home-dashboard-count">4 篇</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="H2O: A Foundation Model Bridging Histopathology to Spatial Multi-Omics Profiling">H2O: A Foundation Model Bridging Histopathology to Spatial Multi-Omics Profiling</span></li><li><span class="dpr-home-dashboard-paper-title" title="ScPertComb: A virtual combination therapy model to bridge pharmacogenomic screens and patient single-cell ecosystems">ScPertComb: A virtual combination therapy model to bridge pharmacogenomic screens and patient single-cell ecosystems</span></li><li><span class="dpr-home-dashboard-paper-title" title="Measurement allocation and limits of transfer in cross-study single-cell perturbation prediction">Measurement allocation and limits of transfer in cross-study single-cell perturbation prediction</span></li></ul>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">virtual-cell <strong>3</strong></span><span class="dpr-home-dashboard-tag">spatial-gene <strong>1</strong></span></div>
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
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="CellFluent: Unifying Cell Image Understanding and Generation">CellFluent: Unifying Cell Image Understanding and Generation</span></li><li><span class="dpr-home-dashboard-paper-title" title="What is a cell state? A Schrödinger-inspired cell state language for foundation models of life">What is a cell state? A Schrödinger-inspired cell state language for foundation models of life</span></li><li><span class="dpr-home-dashboard-paper-title" title="What is a cell state? A Schrödinger-inspired cell state language for foundation models of life">What is a cell state? A Schrödinger-inspired cell state language for foundation models of life</span></li></ul>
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

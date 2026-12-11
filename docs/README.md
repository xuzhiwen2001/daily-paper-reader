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
      <span class="dpr-home-dashboard-kicker">2026-12-02 ~ 2026-12-11</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 8 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>5</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>3</dd></div>
  </dl>
  <p class="dpr-home-dashboard-body">最近更新：2026-12-11 18:44:15 UTC<br>状态：成功</p>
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
<p>8篇文献日报已收官：精读5篇、速读3篇，聚焦虚拟细胞、空间组学与单细胞扰动分析。</p>
<p>最值得看的是两篇10分精读——FlashCellGemma 的“单次logit读出+保形校准”，以及 HERO-ST 的“结构条件空间传播预测空间基因表达”。</p>
<p>普通读者可先读这两篇满分工作，再按兴趣速读单细胞prime editing、轨迹风险传播或PerturbNMF。</p>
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
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="FlashCellGemma: Single-Pass Logit Readout and Conformal Calibration for Autoregressive Virtual-Cell Models">FlashCellGemma: Single-Pass Logit Readout and Conformal Calibration for Autoregressive Virtual-Cell Models</span></li><li><span class="dpr-home-dashboard-paper-title" title="HERO-ST: structure-conditioned spatial propagation for histology-based prediction of spatial gene expression">HERO-ST: structure-conditioned spatial propagation for histology-based prediction of spatial gene expression</span></li><li><span class="dpr-home-dashboard-paper-title" title="Morphology-Guided Conditional Autoregressive Negative Binomial Models for Predicting Spatial Gene Expression from Histology">Morphology-Guided Conditional Autoregressive Negative Binomial Models for Predicting Spatial Gene Expression from Histology</span></li></ul>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">virtual-cell <strong>3</strong></span><span class="dpr-home-dashboard-tag">spatial-gene <strong>2</strong></span></div>
</section>
<section class="dpr-home-dashboard-card dpr-home-skim-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">今日累计</span>
      <h3 class="dpr-home-dashboard-title">速读推荐</h3>
    </div>
    <strong class="dpr-home-dashboard-count">3 篇</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Single-cell prime editing for high-resolution phenotyping of variant effects">Single-cell prime editing for high-resolution phenotyping of variant effects</span></li><li><span class="dpr-home-dashboard-paper-title" title="Treatment-aware multiscale graph neural networks for trajectory-informed risk propagation in single-cell transcriptomics">Treatment-aware multiscale graph neural networks for trajectory-informed risk propagation in single-cell transcriptomics</span></li><li><span class="dpr-home-dashboard-paper-title" title="PerturbNMF: Scalable inference, analysis, and annotation of gene programs from Perturb-seq experiments">PerturbNMF: Scalable inference, analysis, and annotation of gene programs from Perturb-seq experiments</span></li></ul>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">virtual-cell <strong>3</strong></span></div>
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

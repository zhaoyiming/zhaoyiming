"""Build the two static homepages from the shared paper list. No dependencies."""
from html import escape
from pathlib import Path
import re

root = Path(__file__).resolve().parent
site = 'https://zhaoyiming.github.io/research-cv/'
github = 'https://github.com/zhaoyiming'
scholar = 'https://scholar.google.com/citations?user=BeujiMAAAAAJ'
mail = 'yzhao517@connect.hkust-gz.edu.cn'
demo = 'https://lightvln-aerial-navigation.warmgame4.chatgpt.site/'
data = 'https://huggingface.co/datasets/mingmingmo/SRCF-UAV'
pdfs = ['Yiming_Zhao_CV_EN.pdf','赵一鸣_CV_CN.pdf']
pages = ['index.html','zh.html']
papers = []
for record in (root/'papers.tex').read_text().split(r'\paper')[1:]:
    line,title,authors = record.splitlines()[:3]
    year,venue,url = re.findall(r'\{(.*?)\}', line)
    title = title.strip()[1:-1].replace('--','–')
    authors = authors.strip()[1:-1].split(r'\qquad')[0].replace(r'\me','Yiming Zhao')
    papers.append((year,venue.replace('--','–'),url,title,authors))
assert len(papers) == 7

def link(url,name):
    return f'<a href="{url}">{name}</a>'

def build(zh):
    def t(en,cn): return cn if zh else en
    lang=t("en","zh-CN")
    name=t('Yiming Zhao','赵一鸣')
    second=t('赵一鸣','Yiming Zhao')
    title=name+' · '+t('UAV perception and navigation','无人机感知与导航')
    bio=t('I study how drones follow language instructions, and how ground sensors detect aircraft and assess flight risk.',
        '我研究无人机如何理解自然语言指令并自主导航，也关注地面系统如何融合雷达与相机观测，识别无人机并判断飞行风险。')
    institution=t('The Hong Kong University of Science and Technology (Guangzhou)','香港科技大学（广州）')
    research=t('Research','研究')
    pubs=t('Publications','论文')
    exp=t('Experience','经历')
    play=t('Watch flight demo','观看飞行演示')
    video=f'<a class="play" href="assets/lightvln.mp4"><svg aria-hidden="true" width="13" height="13" viewBox="0 0 16 16"><path d="M3 1L15 8 3 15Z" fill="currentColor"/></svg>{play}</a>'
    download=t('Download CV','下载简历')
    navcv=f'<a class="download" href="{pdfs[zh]}" download>{download} <svg width="16" height="16" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2v11m-5-5 5 5 5-5M3 14v3h14v-3" stroke="currentColor" stroke-width="1.6" fill="none"/></svg></a>'
    projects=[
      ('LightVLN','navigation',t('Navigation from natural language','从自然语言指令到飞行动作'),
       t('How much of a flight does a drone need to remember? LightVLN stores each past view in one token and compresses the current view from 256 tokens to 32. This keeps the policy small enough to run on a Jetson Orin NX.',
         '无人机执行一条指令时，需要记住多少沿途画面？LightVLN 用一个词元记录每一帧历史观测，再把当前视图从 256 个词元压缩到 32 个，让模型能在机载 Jetson Orin NX 上运行。'),
       [('11.13 Hz',t('Closed-loop decision rate','闭环决策频率')),('36.14%',t('OpenFly unseen success rate','OpenFly 未见场景成功率'))],
       [(papers[5][2],'arXiv'),(github+'/LightVLN',t('Code','代码')),(demo,t('Project & demos','项目与演示'))]),
      ('SRCF-UAV','fusion',t('Finding small aircraft in 3D','用雷达和相机定位小型无人机'),
       t('Radar measures range and motion. A camera provides visual detail. I built a synchronized capture platform with RTK positioning and used both sensors to locate aircraft in 3D. The dataset and trained models are public.',
         '雷达提供距离与运动信息，相机提供外观细节。我搭建了带 RTK 定位的同步采集平台，将两种传感器的观测融合用于无人机三维定位，并公开了数据集和模型权重。'),
       [('20,000+',t('UAV instances','无人机实例')),('91.65%',t('Best mAP in the ICRA paper','ICRA 论文最高 mAP'))],
       [(papers[0][2],t('Paper','论文')),(github+'/SRCF-UAV',t('Code','代码')),(data,t('Dataset','数据集')),(github+'/SRCF-UAV/releases/tag/r50-v2.0',t('Weights','权重'))]),
      ('SQRCF-UAV','stream',t('Detection across consecutive frames','连续观测中的流式检测'),
       t('A detector that starts over on every frame discards useful evidence. SQRCF-UAV carries object queries forward as radar and camera measurements arrive. I tested detection accuracy offline and measured latency on the online prototype.',
         '逐帧独立检测容易丢失历史线索。SQRCF-UAV 在连续的雷达和相机观测之间传递目标查询，跟踪无人机的位置和速度。离线实验评估检测精度，在线原型用于测量系统延迟。'),
       [('88.44%',t('Offline mAP','离线 mAP')),('95 ms',t('Mean online system latency','在线平均系统延迟'))],
       [('#sqrcf-paper',t('Submitted manuscript','在投稿件'))]),
      ('H²MAR','risk',t('When should a flight trigger an alert?','什么样的飞行需要预警？'),
       t('The same trajectory can mean different things depending on flight permissions and the mission. A fast model assesses motion frame by frame. A language model uses context to reassess the risk. The figures below come from an offline study across eight settings.',
         '同一条轨迹在不同授权和任务下，风险可能不同。快速模型逐帧分析飞行行为，大语言模型结合上下文重新判断风险。以下结果来自覆盖八种情境的离线评测。'),
       [('8,921',t('Annotated decisions','标注决策')),('86.92%',t('Risk macro-F1, 4B model','4B 模型风险分类宏平均 F1'))],
       [('#contact',t('Discuss this ongoing work','交流在研工作'))])]
    controls=''
    panels=''
    for i,(project,art,headline,desc,metrics,urls) in enumerate(projects):
        controls+=f'<button data-project="{art}" aria-controls="{art}" aria-pressed="{str(i==0).lower()}">{project}</button>'
        facts=''.join(f'<div><dt>{caption}</dt><dd>{val}</dd></div>' for val,caption in metrics)
        actions=''.join(link(u,n) for u,n in urls)
        panels+=f'''<article class="project" id="{art}">
          <div class="figure"><img src="assets/{art}.svg" width="800" height="284" alt=""><dl>{facts}</dl></div>
          <div class="detail"><h3><span>{project} · </span>{headline}</h3><p>{desc}</p><div class="links">{actions}</div></div>
        </article>'''
    entries=''
    for i,(year,venue,url,paper,authors) in enumerate(papers):
        submitted=venue==r'\submitted'
        key='submitted' if submitted else 'published'
        if submitted: venue=t('Submitted to ICRA 2027','已投稿至 ICRA 2027')
        by=authors.replace('Yiming Zhao','<strong>Yiming Zhao</strong>')
        label=link(url,paper) if url else paper
        citation=f"{authors.replace('*','')}. {paper}. {venue}, {year}." + (f' {url}' if url else '')
        links=link(url,'arXiv' if submitted else ('DOI' if 'doi.org' in url else 'PDF')) if url else ''
        entries+=f'''<article data-status="{key}" id="{('sqrcf-paper' if i==6 else 'paper-'+str(i))}">
          <time>{year}</time><div><h3 lang="en">{label}</h3><p class="authors" lang="en">{by}</p>
          <p class="venue">{venue}</p></div><div class="paper-actions">{links}
          <button data-cite="{escape(citation)}" aria-label="{t('Cite','引用')} {paper}">{t('Cite','引用')}</button></div></article>'''
    records=[
      ('2024 — '+t('present','至今'),institution,t('PhD student, Internet of Things','物联网学域博士研究生')),
      ('2020 — 2023',t('Nanjing University of Aeronautics and Astronautics','南京航空航天大学'),t('Master’s in Software Engineering','软件工程硕士')),
      ('2016 — 2020',t('Henan University','河南大学'),t('Bachelor’s in Network Engineering','网络工程学士')),
      ('2018 — 2019',t('Yuan Ze University','元智大学'),t('Exchange in Information Engineering','资讯工程专业交换生'))]
    jobs=[
      ('2022 — 2024',t('NIO','蔚来汽车'),t('Speech algorithms · Beijing','语音算法 · 北京')),
      ('2021',t('Tencent AI Lab','腾讯 AI Lab'),t('Speech algorithm intern · Shenzhen','语音算法实习生 · 深圳')),
      ('ICRA 2027',t('Academic service','学术服务'),t('Reviewer, IEEE International Conference on Robotics and Automation','IEEE 国际机器人与自动化会议审稿人'))]
    def timeline(rows):
        return ''.join(f'<div><time>{date}</time><h4>{org}</h4><p>{role}</p></div>' for date,org,role in rows)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{bio}">
<link rel="icon" href="assets/favicon.svg"><link rel="stylesheet" href="assets/site.css">
<link rel="alternate" hreflang="en" href="{site}"><link rel="alternate" hreflang="zh-CN" href="{site}zh.html">
<meta property="og:title" content="{title}"><meta property="og:image" content="{site}assets/campus.png">
<script defer src="assets/site.js"></script>
</head>
<body id="top">
<header><div class="wrap"><a class="brand" href="#top">{name}</a>
<nav><a href="#research">{research}</a><a href="#publications">{pubs}</a><a href="#experience">{exp}</a></nav>
<div class="tools"><a id="language" lang="{t('zh-CN','en')}" href="{pages[1-zh]}">{t('中文','English')}</a>{navcv}</div></div></header>
<main>
<div class="wrap intro">
  <div><div class="eyebrow">{t('PhD student &nbsp; / &nbsp; HKUST(GZ)','香港科技大学（广州） &nbsp; / &nbsp; 博士研究生')}</div>
    <h1>{name} <span lang="{t('zh-CN','en')}">{second}</span></h1>
    <p>{bio}</p><p class="affiliation">{t('I’m a PhD student in Internet of Things at the Hong Kong University of Science and Technology (Guangzhou).','我在香港科技大学（广州）物联网学域攻读博士学位，曾在蔚来汽车和腾讯 AI Lab 从事语音算法研究。')}</p>
    <div class="links"><a href="mailto:{mail}">{t('Email','邮箱')}</a>{link(scholar,'Google Scholar')}{link(github,'GitHub')}</div>
  </div>
  <figure><a class="preview" href="assets/lightvln.mp4" aria-label="{play}"><img src="assets/campus.png" width="1586" height="992" alt="{t('Reconstructed campus used for LightVLN navigation tests','用于 LightVLN 导航实验的三维校园重建模型')}"></a>
  <figcaption>{video}<span>LightVLN &nbsp; · &nbsp; 0:33</span></figcaption></figure>
</div>
<section id="research"><div class="wrap">
  <div class="heading"><h2>{t('Selected research','代表性研究')}</h2><div class="switch" aria-label="{research}">{controls}</div></div>
  <div class="projects" aria-live="polite">{panels}</div>
</div></section>
<section id="publications"><div class="wrap">
 <div class="heading"><h2>{t('Publications & manuscripts','论文与稿件')}</h2>
 <div class="filters">
 <button aria-pressed="true" data-filter="all">{t('All','全部')}</button>
 <button aria-pressed="false" data-filter="published">{t('Published & reports','已发表与报告')}</button>
 <button aria-pressed="false" data-filter="submitted">{t('Submitted','在投')}</button></div></div>
 <div class="papers">{entries}</div>
 <small>* {t('Corresponding author','通讯作者')}</small>
</div></section>
<section id="experience"><div class="wrap"><div class="heading"><h2>{t('Background','个人经历')}</h2><div class="links">{link(pdfs[0],'English CV')}{link(pdfs[1],'中文简历')}</div></div>
 <div class="bio"><div><h3>{t('Education','教育经历')}</h3>{timeline(records)}</div>
 <div><h3>{t('Work & service','工作与学术服务')}</h3>{timeline(jobs)}</div></div></div></section>
</main>
<footer id="contact"><div class="wrap"><a href="mailto:{mail}">{mail}</a><a href="#top">{t('Back to top','返回顶部')} ↑</a></div></footer>
<dialog id="film" aria-label="LightVLN"><div class="bar"><b>LightVLN · {t('Campus navigation','校园导航')}</b><button data-close>{t('Close','关闭')} ×</button></div>
<video controls playsinline preload="none" src="assets/lightvln.mp4"></video>
<p>{t('The instruction is to rise beside the sports courts, fly toward the turquoise tennis courts and stop by the red markings. The two views show the same simulated flight.','飞行指令要求无人机在运动场旁升高，飞向蓝绿色网球场，并在红色标记旁停下。两幅画面分别从第一和第三人称视角展示同一段仿真飞行。')}</p></dialog>
<dialog id="citation" aria-label="{t('Citation','引用')}"><div class="bar"><b>{t('Citation','引用文献')}</b><button data-close>{t('Close','关闭')} ×</button></div><p></p><button class="download" id="copy">{t('Copy citation','复制引用')}</button></dialog>
</body></html>'''

if __name__ == '__main__':
    for code,filename in enumerate(pages):
        (root/filename).write_text(build(code)+'\n')

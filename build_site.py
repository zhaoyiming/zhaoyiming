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
    title=name+' · '+t('Academic CV','学术简历')
    bio=t("My research focuses on aerial vision-and-language navigation, radar–camera fusion for 3D UAV detection, and risk assessment in low-altitude airspace.",
          "研究方向包括无人机视觉语言导航、基于雷达与相机融合的无人机三维检测，以及低空飞行风险评估。")
    availability=t("I am seeking postdoctoral positions and research internships in UAV autonomy, embodied AI, and related areas.",
                   "目前正在寻找无人机自主系统、具身智能等方向的博士后岗位或科研实习机会。")
    institution=t('The Hong Kong University of Science and Technology (Guangzhou)','香港科技大学（广州）')
    research=t('Projects','项目')
    pubs=t('Publications','论文')
    exp=t('Experience','经历')
    play=t('Flight demo','飞行演示')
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
        if art=='navigation':
            actions+=video
        panels+=f'''<article class="project" id="{art}">
          <div class="figure"><img loading="lazy" src="assets/{art}.svg" width="800" height="284" alt=""><dl>{facts}</dl></div>
          <div class="detail"><h3><span>{project} · </span>{headline}</h3><p>{desc}</p><div class="links">{actions}</div></div>
        </article>'''
    entries=''
    # Use public paper events, never repository commits, for the web chronology.
    # For equal months the exact event dates below break ties.
    events = {
        'LightVLN:': ('2026-10-04','Preprint','预印本'),
        'Sensing in Low-altitude': ('2026-10-01','Published','期刊发表'),
        'SRCF-UAV:': ('2026-09-30','IEEE Xplore','IEEE 收录'),
        'SQRCF-UAV:': ('2026-09-15','Submitted','投稿'),
        'UltraSnoop:': ('2023-11-22','Published','期刊发表'),
        'Motion Gesture': ('2022-07-12','Published','期刊发表'),
        'Tencent Speaker': ('2021-09-07','Workshop','研讨会报告'),
    }
    chronology=[]
    for i, paper in enumerate(papers):
        event, = [v for k,v in events.items() if paper[3].startswith(k)]
        chronology.append((event[0],t(*event[1:]),i,paper))
    for date,event,i,(year,venue,url,paper,authors) in sorted(chronology,reverse=True):
        month=int(date[5:7])
        stamp=t('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[month-1]+' '+date[:4],date[:4]+' 年 '+str(month)+' 月')
        submitted=venue==r'\submitted'
        key='submitted' if submitted else 'published'
        if submitted: venue=t('Submitted to ICRA 2027','已投稿至 ICRA 2027')
        by=authors.replace('Yiming Zhao','<strong>Yiming Zhao</strong>')
        label=link(url,paper) if url else paper
        citation=f"{authors.replace('*','')}. {paper}. {venue}, {year}." + (f' {url}' if url else '')
        links=link(url,'arXiv' if submitted else ('DOI' if 'doi.org' in url else 'PDF')) if url else ''
        entries+=f'''<article data-status="{key}" id="{('sqrcf-paper' if i==6 else 'paper-'+str(i))}">
          <div class="event"><time datetime="{date[:7]}">{stamp}</time><span>{event}</span></div><div class="entry"><h3 lang="en">{label}</h3><p class="authors" lang="en">{by}</p>
          <p class="venue">{venue}</p></div><div class="paper-actions">{links}
          <button data-cite="{escape(citation)}" aria-label="{t('Cite','引用')} {paper}">{t('Cite','引用')}</button></div></article>'''
    records=[
      ('2024 – '+t('present','至今'),institution,t('PhD student, Internet of Things','物联网学域博士研究生')),
      ('2020 – 2023',t('Nanjing University of Aeronautics and Astronautics','南京航空航天大学'),t('Master’s in Software Engineering','软件工程硕士')),
      ('2016 – 2020',t('Henan University','河南大学'),t('Bachelor’s in Network Engineering','网络工程学士')),
      ('2018 – 2019',t('Yuan Ze University','元智大学'),t('Exchange in Information Engineering','资讯工程专业交换生'))]
    jobs=[
      ('2022 – 2024',t('NIO','蔚来汽车'),t('Speech algorithms · Beijing','语音算法 · 北京')),
      ('2021',t('Tencent AI Lab','腾讯 AI Lab'),t('Speech algorithm intern · Shenzhen','语音算法实习生 · 深圳'))]
    service=[('2026',t('ICRA 2027 reviewer','ICRA 2027 审稿人'),t('IEEE International Conference on Robotics and Automation','IEEE 国际机器人与自动化会议'))]
    def timeline(rows):
        return ''.join(f'<div class="row"><time>{date}</time><div><h3 class="role">{org}</h3><p>{role}</p></div></div>' for date,org,role in rows)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{bio}">
<link rel="icon" href="assets/favicon.svg"><link rel="stylesheet" href="assets/site.css">
<link rel="alternate" hreflang="en" href="{site}"><link rel="alternate" hreflang="zh-CN" href="{site}zh.html">
<meta property="og:title" content="{title}"><meta property="og:description" content="{bio} {availability}">
<script defer src="assets/site.js"></script>
</head>
<body id="top">
<header><div class="wrap"><a class="brand" href="#top" aria-label="{name}"><img src="assets/favicon.svg" width="27" height="27" alt=""><span>{t('Curriculum vitae','学术简历')}</span></a>
<nav><a href="#experience">{exp}</a><a href="#publications">{pubs}</a><a href="#research">{research}</a></nav>
<div class="tools"><a id="language" lang="{t('zh-CN','en')}" href="{pages[1-zh]}">{t('中文','English')}</a>{navcv}</div></div></header>
<main>
<div class="wrap intro">
 <div class="identity"><h1>{name} <span lang="{t('zh-CN','en')}">{second}</span></h1>
  <div class="links"><a href="mailto:{mail}">{t('Email','邮箱')}</a>{link(scholar,'Google Scholar')}{link(github,'GitHub')}</div>
 </div>
 <div class="summary"><p>{bio}</p><p class="availability">{availability}</p></div>
</div>
<section id="experience" aria-label="{exp}"><div class="wrap bio">
 <div><h2>{t('Education','教育经历')}</h2>{timeline(records)}</div>
 <div><h2>{t('Industry experience','工作与实习经历')}</h2>{timeline(jobs)}
 <h2>{t('Academic service','学术服务')}</h2>{timeline(service)}</div>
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
<section id="research"><div class="wrap">
  <div class="heading"><h2>{t('Research projects','研究项目')}</h2><div class="switch" aria-label="{research}">{controls}</div></div>
  <div class="projects" aria-live="polite">{panels}</div>
</div></section>
</main>
<footer id="contact"><div class="wrap"><a href="mailto:{mail}">{mail}</a><div class="links">{link(pdfs[0],'English CV')}{link(pdfs[1],'中文简历')}<a href="#top">{t('Back to top','返回顶部')} ↑</a></div></div></footer>
<dialog id="film" aria-label="LightVLN"><div class="bar"><b>LightVLN · {t('Campus navigation','校园导航')}</b><button data-close>{t('Close','关闭')} ×</button></div>
<video controls playsinline preload="none" src="assets/lightvln.mp4"></video>
<p>{t('The instruction is to rise beside the sports courts, fly toward the turquoise tennis courts and stop by the red markings. The two views show the same simulated flight.','飞行指令要求无人机在运动场旁升高，飞向蓝绿色网球场，并在红色标记旁停下。两幅画面分别从第一和第三人称视角展示同一段仿真飞行。')}</p></dialog>
<dialog id="citation" aria-label="{t('Citation','引用')}"><div class="bar"><b>{t('Citation','引用文献')}</b><button data-close>{t('Close','关闭')} ×</button></div><p></p><button class="download" id="copy">{t('Copy citation','复制引用')}</button></dialog>
</body></html>'''

if __name__ == '__main__':
    for code,filename in enumerate(pages):
        (root/filename).write_text(build(code)+'\n')

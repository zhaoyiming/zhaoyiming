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
    line,title,authors,rank = record.splitlines()[:4]
    year,venue,url = re.findall(r'\{(.*?)\}', line)
    title = title.strip()[1:-1].replace('--','–')
    authors = authors.strip()[1:-1].split(r'\qquad')[0].replace(r'\me','Yiming Zhao')
    papers.append((year,venue.replace('--','–'),url,title,authors,rank.strip()[1:-1]))
assert len(papers) == 7

def link(url,name):
    return f'<a href="{url}">{name}</a>'

def build(zh):
    def t(en,cn): return cn if zh else en
    lang=t("en","zh-CN")
    name=t('Yiming Zhao','赵一鸣')
    second=t('赵一鸣','Yiming Zhao')
    title=name+' · '+t('Academic CV','学术简历')
    bio=t("My research focuses on low-altitude intelligence and embodied AI. I study multimodal perception, vision-and-language navigation, and autonomous decision-making for UAVs.",
          "研究方向为低空智能与具身智能，聚焦无人机多模态感知、视觉语言导航与自主决策。")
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
    groups = [
      (t('Low-altitude perception and early warning','低空感知与风险预警'), [
        ('SRCF-UAV','fusion',t('3D UAV detection','无人机三维检测'),
         t('For Phase I of HKUST(GZ)’s low-altitude economy project with Asmote, I built a synchronized radar, camera and RTK platform. I fused radar returns with image features to locate UAVs in 3D.',
           '在香港科技大学（广州）与智慧尘埃（Asmote）合作的低空经济项目一期中，我搭建了雷达、相机与 RTK 同步采集平台，融合雷达回波和图像特征，实现无人机三维定位。'),
         [('20,000+',t('UAV instances','无人机实例')),('91.65%',t('Peak mAP (ICRA paper)','ICRA 论文最高 mAP'))],
         [(papers[0][2],t('Paper','论文')),(github+'/SRCF-UAV',t('Code','代码')),(data,t('Dataset','数据集')),(github+'/SRCF-UAV/releases/tag/r50-v2.0',t('Weights','权重'))]),
        ('SQRCF-UAV','stream',t('Streaming detection','流式三维检测'),
         t('I extended radar–camera fusion to continuous observations. Passing object queries from frame to frame lets the detector update a drone’s position and velocity as new measurements arrive.',
           '我将雷达与相机融合从单帧检测扩展到连续观测。模型在相邻帧间传递目标查询，随新观测更新无人机的位置与速度，并在在线原型上评估实时性。'),
         [('88.44%',t('Offline mAP','离线 mAP')),('95 ms',t('Mean system latency','平均系统延迟'))],
         [('#sqrcf-paper',t('Submitted manuscript','在投稿件'))]),
        ('H²MAR','risk',t('Flight risk assessment','飞行风险评估'),
         t('A flight path can be routine for an authorized inspection and unsafe in another context. I pair frame-by-frame motion analysis with a language model that checks permissions and mission constraints.',
           '同一条航迹可能是获准执行的巡检任务，也可能需要触发预警。我用快速模型逐帧分析飞行行为，再由大语言模型结合飞行授权和任务要求复核风险等级。'),
         [('8,921',t('Annotated decisions','标注决策')),('86.92%',t('Offline macro-F1 (4B)','离线宏平均 F1（4B）'))],
         [('#contact',t('Discuss this work','交流在研工作'))])
      ]),
      (t('Embodied AI and aerial navigation','具身智能与无人机导航'), [
        ('LightVLN','navigation',t('Onboard vision-and-language navigation','机载视觉语言导航'),
         t('LightVLN follows flight instructions using a compact visual memory. It stores each past frame in one token and compresses the current view from 256 tokens to 32. I tested the policy on a DJI M350 RTK with a Jetson Orin NX in a hardware-in-the-loop setup.',
           'LightVLN 用紧凑的视觉记忆执行自然语言飞行指令。每帧历史画面只保留一个词元，当前视图从 256 个词元压缩到 32 个。我在搭载 Jetson Orin NX 的大疆 M350 RTK 上完成了闭环硬件在环验证。'),
         [('11.13 Hz',t('Closed-loop decision rate','闭环决策频率')),('36.14%',t('OpenFly unseen success rate','OpenFly 未见场景成功率'))],
         [(papers[5][2],'arXiv'),(github+'/LightVLN',t('Code','代码')),(demo,t('Project & demos','项目与演示'))]),
        ('RUA','rua',t('Navigation decisions for UAVs','无人机导航决策'),
         t('I use RUA to match each part of a flight instruction to the drone’s camera view and past actions. My focus is on timing the turn at a landmark and slowing down early enough to stop at the destination.',
           '我用 RUA 技术将分段飞行指令与机载画面、历史动作对齐，研究无人机如何在经过地标时准确转向，并在接近目标时及时减速，避免飞过终点。'),
         [(t('Turning','转向'),t('When to change course','判断转弯时机')),(t('Stopping','停机'),t('When to slow down','判断减速时机'))],
         [])
      ])
    ]
    # The RUA card illustrates the navigation task with a route from our LightVLN paper.
    figures = {
        'fusion': ('srcf-system', 'SRCF-UAV', 1,
                   t('Radar and camera fusion for 3D UAV detection', '雷达与相机融合的无人机三维检测框架')),
        'stream': ('sqrcf-system', 'SQRCF-UAV', 1,
                   t('Object queries across successive frames', '跨帧传递目标查询的流式检测框架')),
        'risk': ('h2mar-overview', 'H²MAR', 1,
                 t('Risk assessment across a gap in UAV detections', '无人机短暂漏检前后的风险评估')),
        'navigation': ('lightvln-overview', 'LightVLN', 1,
                       t('LightVLN architecture and hardware-in-the-loop evaluation', '轻量导航模型与硬件在环闭环评测')),
        'rua': ('lightvln-route', 'LightVLN', 5,
                t('Navigation example from LightVLN, from the library to the sports field', 'LightVLN 校园导航示例，从图书馆飞向运动场')),
    }
    sections = []
    for title_group, projects in groups:
        panels = []
        for project,art,headline,desc,metrics,urls in projects:
            facts=''.join(f'<div><dt>{caption}</dt><dd>{val}</dd></div>' for val,caption in metrics)
            actions=''.join(link(u,n) for u,n in urls)
            if art=='navigation':
                actions+=video
            filename,source,number,alt=figures[art]
            src=f'assets/figures/{filename}.png'
            cap=source+t(f' · Fig. {number}',f' · 图 {number}')
            if art=='rua':
                cap+=t(' · Navigation example',' · 导航场景示例')
            resources=f'<div class="links">{actions}</div>' if actions else ''
            panels.append(f'''<article class="project" id="{art}">
          <div class="figure">
            <a class="paper-figure" href="{src}" aria-haspopup="dialog">
              <img loading="lazy" decoding="async" src="{src}" alt="{alt}">
              <span class="figure-caption"><span>{cap}</span><span>{t('Enlarge','放大')} <svg aria-hidden="true" width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6.5" cy="6.5" r="5"/><path d="M10 10l5 5M4 6.5h5m-2.5-2.5v5"/></svg></span></span>
            </a>
            <dl>{facts}</dl>
          </div>
          <h4>{project} <span>{headline}</span></h4><p>{desc}</p>{resources}
        </article>''')
        sections.append(f'''<div class="theme">
        <h3>{title_group}</h3>
        <div class="projects">{"".join(panels)}</div>
      </div>''')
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
    for date,event,i,(year,venue,url,paper,authors,rank) in sorted(chronology,reverse=True):
        month=int(date[5:7])
        stamp=t('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[month-1]+' '+date[:4],date[:4]+' 年 '+str(month)+' 月')
        submitted=venue==r'\submitted'
        key='submitted' if submitted else 'published'
        if submitted: venue=t('Submitted to ICRA 2027','已投稿至 ICRA 2027')
        badge = f'<span class="rank">{rank}</span>' if rank else ''
        by=authors.replace('Yiming Zhao','<strong>Yiming Zhao</strong>')
        label=link(url,paper) if url else paper
        citation=f"{authors.replace('*','')}. {paper}. {venue}, {year}." + (f' {url}' if url else '')
        links=link(url,'arXiv' if submitted else ('DOI' if 'doi.org' in url else 'PDF')) if url else ''
        entries+=f'''<article data-status="{key}" id="{('sqrcf-paper' if i==6 else 'paper-'+str(i))}">
          <div class="event"><time datetime="{date[:7]}">{stamp}</time><span>{event}</span></div><div class="entry"><h3 lang="en">{label}</h3><p class="authors" lang="en">{by}</p>
          <p class="venue">{venue}{badge}</p></div><div class="paper-actions">{links}
          <button data-cite="{escape(citation)}" aria-label="{t('Cite','引用')} {paper}">{t('Cite','引用')}</button></div></article>'''
    supervisor = link('https://facultyprofiles.hkust-gz.edu.cn/faculty-personal-page/ZHENG-Xinhu/xinhuzheng',
                      t('Prof. Xinhu Zheng','郑心湖教授'))
    records=[
      ('2024 – '+t('present','至今'),institution,t('PhD student, Internet of Things','物联网学域博士研究生'),
       t(f'Supervisor: {supervisor}<br>Seamless Connectivity and Connected Intelligence Center (SC²I)<br>Guangdong Provincial Key Laboratory of Integrated Communication, Sensing and Computation for Ubiquitous Internet of Things',
         f'导师：{supervisor}<br>全域互连与网联智能研究中心（SC²I）<br>广东省通感算交叉融合泛在物联网重点实验室')),
      ('2020 – 2023',t('Nanjing University of Aeronautics and Astronautics','南京航空航天大学'),t('Master’s in Software Engineering','软件工程硕士'),''),
      ('2016 – 2020',t('Henan University','河南大学'),t('Bachelor’s in Network Engineering','网络工程学士'),''),
      ('2018 – 2019',t('Yuan Ze University','元智大学'),t('Exchange in Information Engineering','资讯工程专业交换生'),'')]
    jobs=[
      ('2022 – 2024',t('NIO','蔚来汽车'),t('Speech algorithms · Beijing','语音算法 · 北京'),
       t('I improved multichannel speech separation to raise wake-word detection by 5% and deployed echo suppression and audiovisual voice activity detection in the NIO ET5 2.2 release.',
         '改进车载多通道语音分离模型，将唤醒率提升 5%，并在蔚来 ET5 2.2 上线声学回声抑制和音视频融合语音活动检测模块。')),
      ('2021',t('Tencent AI Lab','腾讯 AI Lab'),t('Speech algorithm intern · Shenzhen','语音算法实习生 · 深圳'),
       t('I improved speaker embeddings with SFace loss, mixture-of-experts models and dynamic pruning as part of the team that placed third in the VoxSRC 2021 speaker diarization track (Track 4).',
         '采用 SFace 损失、混合专家模型与动态剪枝改进声纹识别模型，所在团队获 VoxSRC 2021 说话人分段聚类赛道（Track 4）第三名。'))]
    service=t('I review for IEEE Transactions on Wireless Communications (TWC), AAAI, and ICRA.',
              '担任 IEEE Transactions on Wireless Communications（TWC）、AAAI 和 ICRA 审稿人。')
    def timeline(rows):
        return ''.join(f'<div class="row"><time>{date}</time><div><h3 class="role">{org}</h3><p>{role}</p>'
                       + (f'<p class="note">{detail}</p>' if detail else '') + '</div></div>'
                       for date,org,role,detail in rows)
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
  <div class="service"><h3 class="role">{t('Academic service','学术服务')}</h3><p>{service}</p></div></div>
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
  <h2>{t('Research projects','研究项目')}</h2>
  {''.join(sections)}
</div></section>
</main>
<footer id="contact"><div class="wrap"><a href="mailto:{mail}">{mail}</a><div class="links">{link(pdfs[0],'English CV')}{link(pdfs[1],'中文简历')}<a href="#top">{t('Back to top','返回顶部')} ↑</a></div></div></footer>
<dialog id="figure-view" aria-labelledby="figure-title">
 <div class="bar"><b id="figure-title"></b><button data-close>{t('Close','关闭')} ×</button></div>
 <div class="figure-scroll" tabindex="0"><img alt=""></div>
 <p></p>
 <div class="figure-tools"><button id="figure-zoom"></button><a target="_blank" rel="noopener">{t('Full resolution','查看原图')} ↗</a></div>
</dialog>
<dialog id="film" aria-label="LightVLN"><div class="bar"><b>LightVLN · {t('Campus navigation','校园导航')}</b><button data-close>{t('Close','关闭')} ×</button></div>
<video controls playsinline preload="none" src="assets/lightvln.mp4"></video>
<p>{t('The instruction is to rise beside the sports courts, fly toward the turquoise tennis courts and stop by the red markings. The two views show the same simulated flight.','飞行指令要求无人机在运动场旁升高，飞向蓝绿色网球场，并在红色标记旁停下。两幅画面分别从第一和第三人称视角展示同一段仿真飞行。')}</p></dialog>
<dialog id="citation" aria-label="{t('Citation','引用')}"><div class="bar"><b>{t('Citation','引用文献')}</b><button data-close>{t('Close','关闭')} ×</button></div><p></p><button class="download" id="copy">{t('Copy citation','复制引用')}</button></dialog>
</body></html>'''

if __name__ == '__main__':
    for code,filename in enumerate(pages):
        (root/filename).write_text(build(code)+'\n')

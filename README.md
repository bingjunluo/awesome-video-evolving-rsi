<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.webp">
    <img src="assets/banner-light.webp" width="100%" alt="Awesome Video-RSI — Self-Improvement in Video Understanding">
  </picture>
</p>

<h1 align="center">🕶️ Awesome Video-RSI</h1>

<p align="center"><strong>A curated list of papers on self-improvement in video understanding and video-language models.</strong></p>

<p align="center">
  <a href="https://github.com/sindresorhus/awesome"><img src="https://raw.githubusercontent.com/sindresorhus/awesome/main/media/badge.svg" alt="Awesome" height="20"></a>
  <a href="papers.md"><img src="https://img.shields.io/badge/Papers-32-117469?labelColor=424c58" alt="Papers 32" height="20"></a>
  <a href="#updates"><img src="https://img.shields.io/badge/Updated-2026--12--21-376d95?labelColor=424c58" alt="Updated 2026-12-21" height="20"></a>
  <a href="#contributing"><img src="https://img.shields.io/badge/PRs-welcome-377a54?labelColor=424c58" alt="PRs welcome" height="20"></a>
</p>

<p align="center">
  <a href="#papers"><strong>Papers</strong></a> &nbsp;·&nbsp; <a href="papers.md"><strong>Index</strong></a> &nbsp;·&nbsp; <a href="#updates"><strong>Updates</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bingjunluo/awesome-video-evolving-rsi/issues/new?title=%5BPaper%5D%20&amp;body=%2A%2APaper%20title%20and%20link%2A%2A%0A%3C%21--%20arXiv%2C%20DOI%2C%20or%20publisher%20URL%20--%3E%0A%0A%2A%2AVideo%20task%2A%2A%0A%0A%2A%2AWhat%20feedback%20does%20the%20system%20receive%3F%2A%2A%0A%0A%2A%2AWhat%20changes%20after%20feedback%2C%20and%20how%20is%20it%20reused%3F%2A%2A%0A%3C%21--%20Model%20weights%2C%20agent%20workflow%2C%20memory%2C%20tools%2C%20or%20skills.%20--%3E%0A%0A%2A%2AMethod%20evidence%2A%2A%0A%3C%21--%20Point%20to%20the%20relevant%20section%20or%20figure.%20--%3E%0A%0A%2A%2AOfficial%20code%2C%20project%20page%2C%20or%20publication%20record%20%28if%20available%29%2A%2A%0A"><strong>Suggest&nbsp;a&nbsp;paper</strong></a>
</p>

> [!NOTE]
> **What is Recursive Self-Improvement (RSI) in video understanding?**
>
> RSI enables video understanding systems to iteratively analyze their own behavior, identify limitations, and refine their capabilities through feedback. Each improved system participates in its own next round of improvement, forming a recursive loop.
>
> This collection focuses on RSI and related self-evolving approaches across four dimensions — **agent harnesses, model weights, reusable memory, and tools & skills**.

<details>
<summary><strong>Research map</strong></summary>
<br>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/overview-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/overview-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/overview-dark.svg">
  <img src="assets/overview-light.svg" width="100%" loading="lazy" alt="Feedback from a video task guides the next round of self-improvement. The system can revise its agent harness, model weights, reusable memory, or tools and skills.">
</picture>
</details>

<!-- catalog:stats -->
<details>
<summary><strong>Statistics</strong></summary>
<br>
<p align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/targets-dark.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/targets-light.svg#still">
  <source media="(prefers-color-scheme: dark)" srcset="assets/targets-dark.svg">
  <img src="assets/targets-light.svg" width="440" loading="lazy" alt="Primary update targets. Agent harness 16, Model weights 9, Reusable memory 3, Tools &amp; skills 4.">
</picture>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/submissions-dark.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/submissions-light.svg#still">
  <source media="(prefers-color-scheme: dark)" srcset="assets/submissions-dark.svg">
  <img src="assets/submissions-light.svg" width="440" loading="lazy" alt="First arXiv submissions among listed papers through 2026-12-21. 2026-05 (2), 2026-06 (0), 2026-07 (0), 2026-08 (2), 2026-09 (4), 2026-10 (4), 2026-11 (7), 2026-12 (13).">
</picture>
</p>
<p align="center"><a href="data/README.md#browse-by-update-target">Browse by target</a> · <a href="data/README.md#monthly-counts">Monthly counts</a> · <a href="data/README.md">Counting rules</a> · <a href="data/papers.json">Paper data (JSON)</a></p>
</details>
<!-- /catalog:stats -->

<a name="updates"></a>

<!-- catalog:list -->
## 🔥 Updates

- **2026-12-21** — Added 5 papers on harness evolution, reusable skills, and video data curation, bringing the collection to 32 papers.
- **2026-12-14** — Added 13 papers on agent harness evolution, self-improving video models, and adaptive memory, bringing the collection to 27 papers.
- **2026-12-04** — Released the initial collection of 14 papers on self-improvement in video understanding.

<a name="papers"></a>

## 📄 Papers

- Video-RSI [\[Paper\]](https://arxiv.org/abs/2609.37950) [\[GitHub\]](https://github.com/bingjunluo/Video-RSI) [\[Project\]](https://bingjunluo.github.io/Video-RSI/)\
  *Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution*\
  Bingjun&nbsp;Luo, Jialin&nbsp;Guo, Siqi&nbsp;Li
- MetaVideoAgent [\[Paper\]](https://arxiv.org/abs/2608.04587) [\[GitHub\]](https://github.com/Alibaba-VELLDEPTH/MetaVideoAgent)\
  *MetaVideoAgent: Automated Video-Agent Evolution for Long-Form Video Understanding*\
  Benlei&nbsp;Cui, Ruize&nbsp;Wang, Junjie&nbsp;Li, Jinhao&nbsp;Chen, Longtao&nbsp;Huang, Yinghao&nbsp;Chen, Yuwen&nbsp;Zhai, Jingqun&nbsp;Tang, Ruijian&nbsp;Jia, Weiwei&nbsp;Wu, Pengfei&nbsp;Sun, Haiwen&nbsp;Hong
- VideoHarness-RSI [\[Paper\]](https://arxiv.org/abs/2608.24302) [\[GitHub\]](https://github.com/Tencent/VideoHarness-RSI)\
  *VideoHarness-RSI: Recursive Harness Self-Improvement for Long-Video Understanding with Frozen Vision-Language Models* · [NeurIPS 2026 Meta-Agents Workshop Poster](https://neurips.cc/virtual/2026/169833)\
  Guoyang&nbsp;Xu, Hao&nbsp;Chen
- Flex-RSI [\[Paper\]](https://arxiv.org/abs/2611.08946) [\[GitHub\]](https://github.com/flex-rsi/rsi-bench) [\[Project\]](https://flex-rsi.github.io/)\
  *Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents*\
  Jingdong&nbsp;Zhang, Jionghao&nbsp;Wang, Zhengming&nbsp;Yu, Yancheng&nbsp;Cai, Wei&nbsp;Chow, Chris&nbsp;Choy, Zhiyang&nbsp;Dou, Hang&nbsp;Hua, Jiachen&nbsp;Li, Zhixuan&nbsp;Liu, Chen&nbsp;Wang, Songlin&nbsp;Wei, Siyuan&nbsp;Yang, Yu&nbsp;Yuan, Xiaohang&nbsp;Zhan, Yucheng&nbsp;Zhang, Shuhong&nbsp;Zheng, Xin&nbsp;Li, Lingjie&nbsp;Liu, Wojciech&nbsp;Matusik, Zhengzhong&nbsp;Tu, Wenping&nbsp;Wang
- EvoGround [\[Paper\]](https://arxiv.org/abs/2605.13803) [\[GitHub\]](https://github.com/minjoong507/EvoGround) [\[Project\]](https://minjoong507.github.io/projects/EvoGround/)\
  *EvoGround: Self-Evolving Video Agents for Video Temporal Grounding* · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153727)\
  Minjoon&nbsp;Jung, Byoung-Tak&nbsp;Zhang, Lorenzo&nbsp;Torresani
- RECAST [\[Paper\]](https://arxiv.org/abs/2611.40290) [\[GitHub\]](https://github.com/WhiteVentral/RECAST-code) [\[Project\]](https://whiteventral.github.io/RECAST/)\
  *RECAST: Training-Based Recursive Self-Improvement in VideoLLM*\
  Weijie&nbsp;Zhu, Yuzhe&nbsp;Zhang, Siyi&nbsp;Guo, Anzhi&nbsp;Lv, Hanyu&nbsp;Fu, Tianyi&nbsp;Ding, Feiran&nbsp;Liu, Rongpeng&nbsp;Zhu, Xin&nbsp;Wei, Zhiyu&nbsp;Lin, Hongbo&nbsp;Sun, Ye&nbsp;Yuan, Han&nbsp;Fang, Hao&nbsp;Sun
- VideoEvoHarness [\[Paper\]](https://arxiv.org/abs/2610.15389) [\[GitHub\]](https://github.com/Wei-Xin-Xu/VideoEvoHarness)\
  *VideoEvoHarness: Self Evolving Agent Harness from Unlabeled Videos for Video Understanding*\
  Weixin&nbsp;Xu, Yifan&nbsp;Liu, Yi&nbsp;Wang, Mingfei&nbsp;Rong, Zhenyu&nbsp;Yang, Zhisheng&nbsp;Zhong, Shengsheng&nbsp;Qian, Changsheng&nbsp;Xu
- StreamAPD [\[Paper\]](https://arxiv.org/abs/2612.11333) [\[GitHub\]](https://github.com/Alexios-hub/StreamAPD) [\[Project\]](https://alexios-hub.github.io/StreamAPD-Page/)\
  *StreamAPD: Self-Improving Offline Video LLMs for Online Interaction via Agentic Policy Distillation*\
  Hongbo&nbsp;Liu, Peixian&nbsp;Chen, Kai&nbsp;Zou, Dian&nbsp;Zheng, Xiaozhe&nbsp;Li, Zican&nbsp;Hu, Peiyuan&nbsp;Zhang, Mengdan&nbsp;Zhang, Sihan&nbsp;Liu, Wei&nbsp;Liu, Weibo&nbsp;Gu, Shengjie&nbsp;Zhao
- OmniMemory [\[Paper\]](https://arxiv.org/abs/2612.17453) [\[GitHub\]](https://github.com/Donghua-Cai/OmniMemory) [\[Plugin\]](https://github.com/QwenLM/Qwen-MM-Plugins/tree/main/src/capabilities/omni-memory)\
  *OmniMemory: Towards Unified Omnimodal Memory for Long-Horizon Interactive Assistants*\
  Donghua&nbsp;Cai, Yunfei&nbsp;Chu, Yongheng&nbsp;Deng, Ruixun&nbsp;Liu, Yuxuan&nbsp;Wang, Hongcheng&nbsp;Liu, Jin&nbsp;Xu, Ju&nbsp;Ren
- CAMEL [\[Paper\]](https://arxiv.org/abs/2612.12962) [\[GitHub\]](https://github.com/harry0021/CAMEL) [\[Project\]](https://harry0021.github.io/CAMEL/)\
  *CAMEL: Capability-Aware Motif Self-Evolution for Video LLMs*\
  Yuchen&nbsp;Sun, Siyuan&nbsp;Cheng, Shi-Zhe&nbsp;Chen, Yixin&nbsp;Qin, Yifan&nbsp;Wang, Jinwen&nbsp;Luo, Bozhong&nbsp;Tian, Zheng&nbsp;Wei, Wei&nbsp;Xi
- VCC [\[Paper\]](https://arxiv.org/abs/2612.06693) [\[GitHub\]](https://github.com/seongsuha/VCC)\
  *Learning to Compile Video Corpora for Agentic Analysis*\
  Seongsu&nbsp;Ha, Baiqi&nbsp;Li, Gedas&nbsp;Bertasius
- VideoEvolve (Video Temporal Grounding) [\[Paper\]](https://arxiv.org/abs/2610.01766)\
  *VideoEvolve: Evolving Agent Harnesses for Video Temporal Grounding*\
  Bingjun&nbsp;Luo, Yuhuan&nbsp;Fan, Jialin&nbsp;Guo, Siqi&nbsp;Li
- EvoVid [\[Paper\]](https://arxiv.org/abs/2605.21931) [\[Project\]](https://huangshiqi128.github.io/EvoVid/)\
  *EvoVid: Temporal-Centric Self-Evolution for Video Large Language Models*\
  Shiqi&nbsp;Huang, Ziyue&nbsp;Wang, Zhongrong&nbsp;Zuo, Han&nbsp;Qiu, Qi&nbsp;She, Bihan&nbsp;Wen
- VideoHarness-SRSI [\[Paper\]](https://arxiv.org/abs/2610.19424) [\[Project\]](https://zihaolinqz.github.io/VHarness-SRSI/)\
  *VideoHarness-SRSI: Structured Recursive Self-Improvement for Video Understanding Harness*\
  Zihao&nbsp;Lin, Haoyu&nbsp;Dong, Haobo&nbsp;Xu, Chi-Chih&nbsp;Chang, Xuying&nbsp;Ning, Yinglong&nbsp;Xia, Shuang&nbsp;Yang, Zhuokai&nbsp;Zhao, Xinying&nbsp;Song, Dongfang&nbsp;Liu, Lifu&nbsp;Huang, Yang&nbsp;Song, Qifan&nbsp;Wang
- BiFocal [\[Paper\]](https://arxiv.org/abs/2611.39242) [\[GitHub\]](https://github.com/Jiangwen-Dong/BiFocal)\
  *BiFocal: Self-Evolving Local-Global Memory Agents for Long-Video Reasoning*\
  Jiangwen&nbsp;Dong, Hao&nbsp;Lan, Wanyu&nbsp;Lin
- OmniHarness-RSI [\[Paper\]](https://arxiv.org/abs/2611.32951)\
  *OmniHarness-RSI: Modality-Aware Harness Evolution for Omnimodal Understanding*\
  Shilin&nbsp;Ma, Xingming&nbsp;Shui, Jinglin&nbsp;Chen, Zetong&nbsp;Zhao, Jingqi&nbsp;Tian, Deyi&nbsp;Zhu, Yansong&nbsp;Tang
- EvoMem [\[Paper\]](https://arxiv.org/abs/2611.25889)\
  *EvoMem: Self-Evolving Skills for Time-Aware Long Video Memory Agents*\
  Yutong&nbsp;Guan, Meixing&nbsp;Shi, Haoran&nbsp;Sun, Bing&nbsp;Sun, Yuxiang&nbsp;Cai, Yankai&nbsp;Jiang
- VideoEvolve (Memory and Retrieval) [\[Paper\]](https://arxiv.org/abs/2610.10183)\
  *VideoEvolve: Co-Evolving Memory and Retrieval for Long Video Understanding*\
  Yongchao&nbsp;Xu, Bowen&nbsp;Ye, Jiefeng&nbsp;Gan, Junkai&nbsp;Ma, Wenzhao&nbsp;Li, Sen&nbsp;Tao, Yi&nbsp;Wei, Jiawei&nbsp;Liu
- VidHarness [\[Paper\]](https://arxiv.org/abs/2609.38413)\
  *VidHarness: Evolving Agent Harnesses for Cost-Efficient Long Video Understanding*\
  Susan&nbsp;Liang, Jianmin&nbsp;Wu, Daxiang&nbsp;Dong
- VideoResearcher [\[Paper\]](https://arxiv.org/abs/2609.19664)\
  *VideoResearcher: Self-Improving Tool Design for Long-Video Understanding*\
  Dingqiang&nbsp;Ye, Dongdi&nbsp;Zhao, Kaishen&nbsp;Wang, Qingqiao&nbsp;Hu, Jingchen&nbsp;Sun, Yijun&nbsp;Liang, Yuqi&nbsp;Jia, Yiqiao&nbsp;Huang, Yunjie&nbsp;Tian, Jiaxing&nbsp;Zhang, Chuanyang&nbsp;Jin, Ke&nbsp;Zhang, Vishal&nbsp;M.&nbsp;Patel, Di&nbsp;Fu
- VideoHarness-SPACE [\[Paper\]](https://arxiv.org/abs/2612.05546)\
  *Constrained Search Spaces for Cost-Efficient Video Understanding Harnesses*\
  Donghyeon&nbsp;Choi, Hyunmin&nbsp;Cho, Byeonghun&nbsp;Lee, Jee&nbsp;Eun&nbsp;Kim, Kyong&nbsp;Hwan&nbsp;Jin
- VideoCoEvo [\[Paper\]](https://arxiv.org/abs/2612.01732)\
  *VideoCoEvo: Co-Evolving Diagnostic Policies and Solver Harnesses for Long-Video Understanding*\
  Yuelin&nbsp;Zhang, Li&nbsp;Zhao, ShuaiHang&nbsp;Sun, Yihao&nbsp;Sun, Xingyu&nbsp;Qian, Yuanxing&nbsp;Xu, Ruijin&nbsp;Jin, Han&nbsp;Zhu, Wenbing&nbsp;Huang
- MORSE [\[Paper\]](https://arxiv.org/abs/2611.30011) [\[Project\]](https://zhangce01.github.io/morse/)\
  *MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research*\
  Ce&nbsp;Zhang, Jianshu&nbsp;Zhang, Jinxi&nbsp;He, Xiyuan&nbsp;Yang, Pan&nbsp;Wang, Han&nbsp;Liu, Katia&nbsp;Sycara, Yaqi&nbsp;Xie
- EvoVAU [\[Paper\]](https://arxiv.org/abs/2611.33808)\
  *EvoVAU: Tool Evolution for Video Anomaly Understanding*\
  Benfeng&nbsp;Wang, Chao&nbsp;Huang, Yudong&nbsp;Cheng, Chengliang&nbsp;Liu, Wei&nbsp;Wang, Wenqi&nbsp;Ren
- PAST [\[Paper\]](https://arxiv.org/abs/2612.16794)\
  *Prefix-Aligned Self-Training for Streaming Video Question Answering*\
  Chenjia&nbsp;Min, Zhiyuan&nbsp;Yang, Yixiao&nbsp;Wei, Chen&nbsp;Wang, Jiajun&nbsp;Peng, Jiesong&nbsp;He, Heming&nbsp;Sun, Shaorui&nbsp;Pi, Chuangxin&nbsp;Zhao, Xuan&nbsp;Zhang
- JoyInside-Perception-VL [\[Paper\]](https://arxiv.org/abs/2612.10616)\
  *JoyInside-Perception-VL: Two-Stage Predictive-Encoder Self-Distillation for Codec-Based Video-Language Models*\
  YuJia&nbsp;Hu, LuYao&nbsp;Wang, JingYi&nbsp;Yuan, JingFu&nbsp;Sun, GangYi&nbsp;Li, ChenJun&nbsp;Ma, Ge&nbsp;Gao, JiaJun&nbsp;Liu, JiaWei&nbsp;Han, ZongHao&nbsp;Qi, TingTing&nbsp;Gao, JianYong&nbsp;Wang, Xu&nbsp;Yang
- Beyond Detection [\[Paper\]](https://arxiv.org/abs/2612.14314)\
  *Beyond Detection: Unified Memory-Guided Forensics for Localising, Attributing, and Discovering Audio-Visual Forgeries*\
  Tharindu&nbsp;Fernando, Clinton&nbsp;Fookes
- VideoGeneralist [\[Paper\]](https://arxiv.org/abs/2612.23244) [\[Project\]](https://joefioresi718.github.io/VideoGeneralist_webpage/)\
  *VideoGeneralist: Coding Agents Are Strong Video Reasoners*\
  Joseph&nbsp;Fioresi, Fabian&nbsp;Caba&nbsp;Heilbron, Shwetha&nbsp;Ram, Mubarak&nbsp;Shah, Pankaj&nbsp;Nathani
- UW-Evolve [\[Paper\]](https://arxiv.org/abs/2612.23990)\
  *UW-Evolve: Failure-Driven Recursive Evolution for Underwater Perception and Control*\
  Chenghao&nbsp;Liu, Haoyu&nbsp;Liu, WenKai&nbsp;Zhang, Yilun&nbsp;Sun, Yuanxiang&nbsp;Wang
- VideoFoundry [\[Paper\]](https://arxiv.org/abs/2612.26190) [\[Project\]](https://mlv.kaist.ac.kr/VideoFoundry/)\
  *VideoFoundry: A Self-Evolving Agentic Data Engine for Scalable Video Collection and Annotation*\
  Seohyun&nbsp;Lee, Dohwan&nbsp;Ko, Jihwan&nbsp;Park, Jinyoung&nbsp;Park, Sihyeon&nbsp;Kim, Joonmyung&nbsp;Choi, Jaewon&nbsp;Chu, Heera&nbsp;Kim, Noo-ri&nbsp;Kim, Minho&nbsp;Kim, Hyunwoo&nbsp;J.&nbsp;Kim
- SubtleLens [\[Paper\]](https://arxiv.org/abs/2612.29005) [\[Project\]](https://junjie-chen.info/agentic-behavioral-perception/)\
  *Agentic Behavioral Perception with SubtleLens: Evolving Harnesses for Nonverbal Shifts in Dyadic Interaction*\
  Junjie&nbsp;Chen, Yanbin&nbsp;Hao, Pengyu&nbsp;Liu, Meng&nbsp;Wang
- VideoAHE [\[Paper\]](https://arxiv.org/abs/2612.30523)\
  *VideoAHE: Annotation-Free Harness Evolution for Multi-Task Video Understanding*\
  Wenhao&nbsp;Zhang, Jiaqi&nbsp;Ma, Yuxuan&nbsp;Chen, Kuanwei&nbsp;Lin, Ge&nbsp;Li

[Paper index](papers.md)
<!-- /catalog:list -->

## Contributing

To suggest a paper or update an entry, open an [issue](https://github.com/bingjunluo/awesome-video-evolving-rsi/issues) or a [pull request](https://github.com/bingjunluo/awesome-video-evolving-rsi/pulls). Include the paper link and any official code or project links.

For new papers, describe the video task, the feedback the system receives, and how it uses the resulting change in a later decision, clip, or task. Please link to the relevant method section. One-off answer corrections without lasting changes are excluded.

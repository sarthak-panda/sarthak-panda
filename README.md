<!-- Header -->
<p align="center">
  <a href="https://www.panda-sarthak.com/">
    <img src="https://capsule-render.vercel.app/api?type=waving&height=230&color=0:07080d,60:1a1c2b,100:e14258&text=Sarthak%20Panda&fontColor=ffffff&fontSize=62&fontAlign=50&fontAlignY=36&desc=Systems%20%E2%80%A2%20CUDA%20%E2%80%A2%20GenAI%20%20%7C%20%20CSE%20Dual%20Degree%20%40%20IIT%20Delhi&descAlign=50&descAlignY=58&descSize=18&animation=fadeIn" alt="Sarthak Panda" />
  </a>
</p>

<p align="center">
  <a href="https://www.panda-sarthak.com/">
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=2600&pause=900&color=E14258&center=true&vCenter=true&width=760&lines=Writing+Linux+kernel+schedulers+and+block+drivers;Squeezing+GPUs+with+CUDA+prefix+scans;Building+LLM-as-a-Judge+and+MCP+evals+%40+Goldman+Sachs;Shipping+small+tools+people+actually+use" alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <a href="https://www.panda-sarthak.com/"><img src="https://img.shields.io/badge/Website-panda--sarthak.com-e14258?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website" /></a>
  <a href="https://www.panda-sarthak.com/Sarthak_Panda_CV.pdf"><img src="https://img.shields.io/badge/Resume-PDF-07080d?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resume" /></a>
  <a href="https://www.linkedin.com/in/panda-sarthak/"><img src="https://img.shields.io/badge/LinkedIn-panda--sarthak-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://leetcode.com/u/panda-sarthak/"><img src="https://img.shields.io/badge/LeetCode-panda--sarthak-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode" /></a>
  <a href="https://x.com/SarthakPanda"><img src="https://img.shields.io/badge/X-@SarthakPanda-000000?style=for-the-badge&logo=x&logoColor=white" alt="X" /></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=sarthak-panda&label=profile%20views&color=e14258&style=flat-square" alt="Profile views" />
</p>

---

## `$ whoami`

```cpp
struct SarthakPanda {
    const char* where   = "IIT Delhi — B.Tech + M.Tech (Dual Degree), CSE · 2022–2027";
    const char* record  = "CGPA 9.05 / 10 · Department Rank 8";
    const char* lately  = "Summer Analyst, GenAI Team @ Goldman Sachs (2026)";
    const char* likes[] = { "Linux kernel", "CUDA", "networks", "LLM evals", "C++" };
    const char* motto   = "if it runs in ring 0 or on an SM, I want to know why it's slow";
};
```

- 🧠 I work across the whole stack: **kernel space** (gang schedulers, blk-mq drivers), **hardware** (CUDA, caches, RISC-V, FPGA), **networks** (TCP Reno/Cubic over UDP, SDN) and **AI infra** (LLM-as-a-Judge, MCP evaluations).
- 🔬 Did research on the **Shortest Vector Problem**: an RP-tree augmented NV-sieve that cuts sieving time from **O(2<sup>0.328n</sup>)** to **O(2<sup>0.207n</sup>)**.
- 🛠️ On the side I build small, polished utilities for my own machine and then ship them for everyone.
- 🌐 Best tour of my work is my site → **[panda-sarthak.com](https://www.panda-sarthak.com/)** (it renders the stack as live 3D scenes).

---

## 💼 Experience

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🏦 Goldman Sachs — GenAI Team</h3>
      <sub><i>Summer Analyst · Hyderabad · May – Jul 2026</i></sub>
      <ul>
        <li>Extended the <b>Auto Evaluation Framework</b> to benchmark LLM responses across modalities and configs.</li>
        <li>Built an <b>LLM-as-a-Judge</b> pipeline for document attachments: correctness vs. ground truth and groundedness.</li>
        <li>Developed <b>multi-server MCP evaluations</b> scoring tool selection, argument correctness and final answers.</li>
        <li>Compared <b>DeepEval, Ragas, MLflow</b> and agent protocols (AG-UI, A2UI, A2A).</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🔬 IIT Delhi — SURA Research Intern</h3>
      <sub><i>Heuristic Sieving for SVP with RP-Trees · Prof. Rajendra Kumar · May – Jun 2024</i></sub>
      <ul>
        <li>Analysed time/space bounds of <b>NV-sieve</b> and <b>angular-LSH</b> SVP solvers to find high-dimension bottlenecks.</li>
        <li>Designed an <b>RP-tree augmented NV-sieve</b> that swaps LSH lookups for defeatist tree searches.</li>
        <li>Proved an asymptotic drop from <b>O(2<sup>0.328n</sup>)</b> to <b>O(2<sup>0.207n</sup>)</b>.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🚀 Featured Projects

### 🧩 Things I shipped

| Project | What it does | Stack |
|---|---|---|
| 🎚️ **[FloatingMediaController](https://github.com/sarthak-panda/FloatingMediaController)** | Always-on-top widget with per-tab and per-app play/pause and **volume** for every media session on Windows. Published on the [Chrome Web Store](https://chromewebstore.google.com/detail/floating-media-controller/ednfbmchhojhghkfbijfmfldjkbhbofb) and [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/float-media-controller-bridge/). [Linux port](https://github.com/sarthak-panda/FloatingMediaController-Linux) in progress. | C# · WPF .NET 8 · MV3 |
| 🔴 **[Low-Battery-Red-Screen-Windows](https://github.com/sarthak-panda/Low-Battery-Red-Screen-Windows)** | Tints every monitor red when the battery is low and unplugged. Click-through, self-healing, ~34 KB, no admin rights. | C · Win32 · CI |
| ✈️ **[FlowSim](https://github.com/sarthak-panda/MSL304-Project)** | Discrete-event simulator + staffing optimiser for service counters (airport security first): finds the lowest-cost lane count under a waiting-time SLA. | C++20 · Docker · Web UI |
| 🌐 **[Portfolio](https://github.com/sarthak-panda/Portfolio)** | My personal site, with the systems stack rendered as interactive 3D scenes and a live GitHub feed. | JavaScript · three.js |

### ⚙️ Systems & low-level

| Project | Highlights |
|---|---|
| 🐧 **[Linux Kernel Gang Scheduler](https://github.com/sarthak-panda/Sem6/tree/main/COL331)** | Custom scheduling class that co-schedules HPC threads across cores · new syscalls (`sys_register_gang`, `sys_exit_gang`, `sys_list`) · IPI-based sync with per-CPU variables |
| 💾 **[Smart Block Device Driver](https://github.com/sarthak-panda/Sem6/tree/main/COL331)** | Loadable module on **blk-mq** · async writes via a workqueue-managed cache · runtime cache tuning through **procfs** · verified on ext4 loopback with direct I/O |
| ⚡ **[CUDA Parallel Matrix Rearrangement](https://github.com/sarthak-panda/Sem6/tree/main/COL380)** | Atomic histograms across block threads · in-block **Blelloch scan** in shared memory for O(log n) prefix sums |
| 📡 **TCP-like Reliable Protocol over UDP (SDN)** | Cumulative ACKs, fast recovery, **TCP Reno & Cubic** · Mininet linear/dumbbell topologies · Jain's fairness index |
| 🗃️ **[Cache Simulator](https://github.com/sarthak-panda/Cache-Simulator)** | m-way set-associative caches · LRU/FIFO · write-back/through · write-allocate options |
| 🖥️ **[RISC-V Processor](https://github.com/sarthak-panda/RISC-V-Processor)** · **[Image Filter on FPGA](https://github.com/sarthak-panda/Image-Filter-For-Xilinx-FPGA-Board-in-VHDL)** | Processor in assembly/HDL · general 3×3 kernel (Sobel-style) filter in VHDL for Xilinx boards |
| 🐚 **[Shell in C++](https://github.com/sarthak-panda/codecrafters-shell-cpp)** · **[Claude Code in Python](https://github.com/sarthak-panda/codecrafters-claude-code-python)** | CodeCrafters builds: a POSIX-ish shell and a coding-agent clone |

### 🤖 AI / ML

| Project | Highlights |
|---|---|
| 🌫️ **[COL851_Project](https://github.com/sarthak-panda/COL851_Project)** | PM2.5 forecasting with **Chronos**, runtime benchmarking and inference-server experiments |
| 👁️ **[COL775_A1](https://github.com/sarthak-panda/COL775_A1)** · **[COL775_A2](https://github.com/sarthak-panda/COL775_A2)** | Deep learning & computer vision assignments |
| ⚖️ **[llm-as-judge-theory](https://github.com/sarthak-panda/llm-as-judge-theory)** | Notes on existing LLM-as-a-Judge work in the public domain |

<details>
<summary><b>📚 More from the archive</b></summary>
<br/>

- **[Delay Analysis & Area Optimisation of Netlists](https://github.com/sarthak-panda/Delay-Analysis-and-Area-Optimalization-of-Netlist-)** — netlist → graph, heuristic area optimisation (fast up to ~500 gates, handles DFFs)
- **[Compiler for a Simple Language of Expressions](https://github.com/sarthak-panda/Compiler-for-Simple-Language-of-Expressions)** — with a hand-rolled AVL tree and min-heap
- **[Parse Tree Visualizer for Prolog in OCaml](https://github.com/sarthak-panda/Parse-Tree-Visualizer-For-Prolog-in-Ocaml)**
- **[Search Engine](https://github.com/sarthak-panda/Search_Engine)** — ranks relevant paragraphs from a corpus and feeds them to an LLM for answers
- **[AVL Tree Visualizer](https://github.com/sarthak-panda/AVL-TREE-VIZUALIZER)** · **[Unlimited Int Calculator](https://github.com/sarthak-panda/Unlimited_Int_calculator)** · **[Trading Simulator & Analyzer](https://github.com/sarthak-panda/Trading-Simulator-And-Analyzer-COP290-Subtask-2-)**
- **[leetcode-revision](https://github.com/sarthak-panda/leetcode-revision)** — LeetCode by topic, every approach with short intuition notes
- **[OS-Course-IITD](https://github.com/sarthak-panda/OS-Course-IITD)** · **[Sem6](https://github.com/sarthak-panda/Sem6)** · **[sem7](https://github.com/sarthak-panda/sem7)** — course material for fellow IITD students

</details>

---

## 🧰 Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=c,cpp,python,cs,bash,ocaml,linux,ubuntu&perline=8" alt="Languages" /><br/>
  <img src="https://skillicons.dev/icons?i=pytorch,sklearn,docker,cmake,git,github,githubactions,vscode&perline=8" alt="Tools" /><br/>
  <img src="https://skillicons.dev/icons?i=dotnet,js,html,css,threejs,nodejs,mysql,latex&perline=8" alt="Web & more" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenMP-1f2937?style=flat-square" />
  <img src="https://img.shields.io/badge/MPI-1f2937?style=flat-square" />
  <img src="https://img.shields.io/badge/Linux_Kernel-FCC624?style=flat-square&logo=linux&logoColor=black" />
  <img src="https://img.shields.io/badge/blk--mq-1f2937?style=flat-square" />
  <img src="https://img.shields.io/badge/Mininet_/_SDN-1f2937?style=flat-square" />
  <img src="https://img.shields.io/badge/VHDL-1f2937?style=flat-square" />
  <img src="https://img.shields.io/badge/MCP-e14258?style=flat-square" />
  <img src="https://img.shields.io/badge/LLM--as--a--Judge-e14258?style=flat-square" />
  <img src="https://img.shields.io/badge/DeepEval_·_Ragas_·_MLflow-e14258?style=flat-square" />
</p>

---

## 🏆 Achievements

- 🎓 **KVPY Scholar** — qualified the national KVPY SX fellowship (2021–22, IISc Bangalore)
- 🔭 **National Top 1%** in **NSEP & NSEA** (Physics and Astronomy Olympiads, IAPT)
- 🥇 **IIT Delhi Semester Merit Award** — top 7% of the batch
- 🤝 **Teaching Intern, NSS IIT Delhi** — taught underprivileged students

---

## 📊 GitHub Stats

<p align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username=sarthak-panda&show_icons=true&hide_border=true&bg_color=07080d&title_color=e14258&icon_color=e14258&text_color=e6e6e6&count_private=true&include_all_commits=true" alt="GitHub stats" />
  <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=sarthak-panda&layout=compact&hide_border=true&bg_color=07080d&title_color=e14258&text_color=e6e6e6&langs_count=8" alt="Top languages" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=sarthak-panda&hide_border=true&background=07080d&ring=e14258&fire=e14258&currStreakLabel=e14258&sideLabels=e6e6e6&currStreakNum=ffffff&sideNums=ffffff&dates=9ca3af" alt="GitHub streak" />
</p>

<p align="center">
  <img width="100%" src="https://ghchart.rshah.org/e14258/sarthak-panda" alt="Contribution chart" />
</p>

---

## 💛 Favorite Anime Girl

<details>
<summary>click to reveal 👀</summary>
<br/>
<img width="100%" alt="Favorite anime girl" src="https://github.com/user-attachments/assets/6cbb84a9-d2d4-4548-9d61-781a0b495960" />
</details>

---

<p align="center">
  <a href="https://www.youtube.com/@panda-sarthak"><img src="https://img.shields.io/badge/YouTube-@panda--sarthak-FF0000?style=flat-square&logo=youtube&logoColor=white" /></a>
  <a href="https://www.twitch.tv/sarthak_panda"><img src="https://img.shields.io/badge/Twitch-sarthak__panda-9146FF?style=flat-square&logo=twitch&logoColor=white" /></a>
</p>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:e14258,40:1a1c2b,100:07080d&height=120&section=footer" />

<a href="https://www.panda-sarthak.com/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/neofetch-dark.svg">
    <img alt="neofetch for sarthak@iitd, with Hoshino Ruby in ASCII" src="assets/neofetch-light.svg">
  </picture>
</a>

<p align="left"><a href="https://www.panda-sarthak.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-website-dark.svg"><img alt="website" width="19.5%" src="assets/btn-website-light.svg"></picture></a> <a href="https://www.panda-sarthak.com/Sarthak_Panda_CV.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-resume-dark.svg"><img alt="resume" width="19.5%" src="assets/btn-resume-light.svg"></picture></a> <a href="https://www.linkedin.com/in/panda-sarthak/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img alt="linkedin" width="19.5%" src="assets/btn-linkedin-light.svg"></picture></a> <a href="https://leetcode.com/u/panda-sarthak/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-leetcode-dark.svg"><img alt="leetcode" width="19.5%" src="assets/btn-leetcode-light.svg"></picture></a> <a href="mailto:cs5221217@iitd.ac.in"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-mail-dark.svg"><img alt="mail" width="19.5%" src="assets/btn-mail-light.svg"></picture></a></p>

hey, I'm Sarthak. I like the parts of a computer most people never look at: the scheduler deciding who runs next, the block layer holding your writes, the GPU warp doing a prefix sum. Lately I've also been teaching LLMs to grade other LLMs.

### `$ dmesg | grep sarthak`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dmesg-dark.svg">
  <img alt="boot log: IIT Delhi, research on SVP sieving, kernel modules, CUDA, Goldman Sachs GenAI" src="assets/dmesg-light.svg">
</picture>

### `$ sudo pacman -S sarthak-tools`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pacman-dark.svg">
  <img alt="pacman installing floating-media-controller, low-battery-red-screen and flowsim" src="assets/pacman-light.svg">
</picture>

stuff I built because it annoyed me, then shipped so it stops annoying you too.

| package | what it does |
|---|---|
| **[floating-media-controller](https://github.com/sarthak-panda/FloatingMediaController)** | one tiny always-on-top window for everything playing on Windows. per-tab volume, which Windows can't do on its own. on the [Chrome Web Store](https://chromewebstore.google.com/detail/floating-media-controller/ednfbmchhojhghkfbijfmfldjkbhbofb) and [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/float-media-controller-bridge/). [Linux port](https://github.com/sarthak-panda/FloatingMediaController-Linux) cooking, because I use Arch. <br><sub>`C#` `WPF .NET 8` `MV3`</sub> |
| **[low-battery-red-screen](https://github.com/sarthak-panda/Low-Battery-Red-Screen-Windows)** | paints every monitor red when you're about to die at 19%. 34 KB, click-through, restarts itself if it crashes. <br><sub>`C` `Win32`</sub> |
| **[flowsim](https://github.com/sarthak-panda/MSL304-Project)** | how many airport security lanes should be open right now? a discrete-event simulator that answers it with a cost, not a vibe. <br><sub>`C++20` `Docker`</sub> |
| **[panda-sarthak.com](https://www.panda-sarthak.com/)** | my site, where the stack from user space down to the GPU is a scrollable 3D scene. <br><sub>`three.js`</sub> |

### `$ lsmod`

```
Module                  Used by
gang_sched              COL331 (Prof. Smruti Sarangi)
smart_blk               COL331 (Prof. Smruti Sarangi)
blelloch_scan           COL380 (Prof. Subodh Kumar)
tcp_over_udp            Computer Networks (Prof. Tarun Mangla)
cachesim                Computer Architecture (Prof. Kolin Paul)
```

- **[gang_sched](https://github.com/sarthak-panda/Sem6/tree/main/COL331)**: a new Linux scheduling class so HPC threads that need each other run *together*. my own syscalls, IPIs, per-CPU state.
- **[smart_blk](https://github.com/sarthak-panda/Sem6/tree/main/COL331)**: blk-mq block driver that soaks up writes in a cache and flushes them from a workqueue. resize the cache live through `/proc`.
- **[blelloch_scan](https://github.com/sarthak-panda/Sem6/tree/main/COL380)**: CUDA matrix rearrangement built on atomic histograms and an in-block upsweep/downsweep scan.
- **tcp_over_udp**: reliable transport on top of UDP, with Reno and Cubic fighting it out on Mininet.
- **[cachesim](https://github.com/sarthak-panda/Cache-Simulator)**: m-way set-associative cache simulator, every write policy you'd want.

also lower down the stack: a [RISC-V processor](https://github.com/sarthak-panda/RISC-V-Processor), an [image filter on an FPGA in VHDL](https://github.com/sarthak-panda/Image-Filter-For-Xilinx-FPGA-Board-in-VHDL), and a [shell in C++](https://github.com/sarthak-panda/codecrafters-shell-cpp).

### `$ ls ~/ml`

- **[COL851_Project](https://github.com/sarthak-panda/COL851_Project)**: forecasting Delhi's PM2.5 with Chronos, then benchmarking how fast it can actually serve.
- **[llm-as-judge-theory](https://github.com/sarthak-panda/llm-as-judge-theory)**: my reading notes on LLM-as-a-judge, from before I built one at work.
- **[codecrafters-claude-code-python](https://github.com/sarthak-panda/codecrafters-claude-code-python)**: a tiny coding agent, built to see how the loop works.

<details>
<summary><code>$ ls ~/.old</code> (first and second year, kept for nostalgia)</summary>
<br>

[netlist delay + area optimiser](https://github.com/sarthak-panda/Delay-Analysis-and-Area-Optimalization-of-Netlist-) ·
[expression compiler](https://github.com/sarthak-panda/Compiler-for-Simple-Language-of-Expressions) ·
[Prolog parse tree visualizer in OCaml](https://github.com/sarthak-panda/Parse-Tree-Visualizer-For-Prolog-in-Ocaml) ·
[search engine](https://github.com/sarthak-panda/Search_Engine) ·
[AVL tree visualizer](https://github.com/sarthak-panda/AVL-TREE-VIZUALIZER) ·
[bigint calculator](https://github.com/sarthak-panda/Unlimited_Int_calculator) ·
[trading simulator](https://github.com/sarthak-panda/Trading-Simulator-And-Analyzer-COP290-Subtask-2-) ·
[leetcode, sorted by pattern](https://github.com/sarthak-panda/leetcode-revision)

and if you're at IITD: [Sem6](https://github.com/sarthak-panda/Sem6), [sem7](https://github.com/sarthak-panda/sem7) and [OS-Course-IITD](https://github.com/sarthak-panda/OS-Course-IITD) are for you.

</details>

### `$ cat /etc/oshi.conf`

```ini
[oshi]
name   = Hoshino Ruby
series = Oshi no Ko
why    = the star in her eye. it's also why this page is pink.
```

<img width="100%" alt="Hoshino Ruby" src="assets/ruby-2.jpg" />

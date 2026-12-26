<picture>
  <!-- テーマを固定した人の画面では、GitHub が prefers-color-scheme を含む条件を書き換えて幅の条件を消す。
       先に来たものが選ばれるので、PC 用を上に置く -->
  <source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <source media="(min-width: 601px) and (prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-sm.svg">
  <img src="./assets/hero-light.svg" width="100%" alt="ask35 — ReDesign the Made in Japan. A tachometer drawn in brush strokes of sumi ink.">
</picture>

I'm **AsK**, CEO and engineer at [KustomApe, inc.](https://kustomape.com) in Yokohama.<br>
A program is a tool for bringing an idea on paper into the real world. I write mine mostly in Rust and Python.

横浜の [KustomApe, inc.](https://kustomape.com) で、代表とエンジニアをしています。<br>
紙の上のアイデアを、コードで動くものにするのが仕事です。

## Now running

- **[4peiron.dev](https://4peiron.dev)** teaches programming by having you write it: 130+ courses in Japanese and English, with code that runs in the browser. Served by Rust (Axum).
- **[Kinetic4](https://kinetic4.ink)** is an index of car parts you explore by maker, from wheels and suspension to tools.
- **[KustomAD](https://github.com/KustomApe/kustomad)** is a live review page for what your coding agent makes. Look, reply, and the answer goes back to the agent.

## Mac tools, built in Rust

| Tool | What it does |
| :-- | :-- |
| **[Audio3ditor](https://github.com/KustomApe/audio3ditor)** | Multitrack audio editor and DAW |
| **[BroadC4ster](https://github.com/KustomApe/broadC4ster)** | Stream to YouTube, Twitch and Kick at the same time |
| **[Net4nalyzer](https://github.com/KustomApe/net4nalyzer)** | See your bandwidth, latency and network security |
| **[P4inter](https://github.com/KustomApe/p4inter)** | Draw on, magnify and zoom any part of the screen |
| **[ScreenC4](https://github.com/KustomApe/screenC4)** | Screenshots, scrolling capture and screen recording |
| **[key4DSP](https://github.com/KustomApe/key4DSP)** | Show the keys you press, on screen |
| **[VEdit](https://github.com/KustomApe/VEdit)** | Write a blog post and publish it from one window |

Most of them install from [my Homebrew tap](https://github.com/KustomApe/homebrew-tap):

```sh
brew tap kustomape/tap
brew trust kustomape/tap
brew install --cask net4nalyzer
```

## Off the clock

- **Cars**: JDM from the '90s, drifting, anything loud that smells of gas. Also working out how to keep them from being stolen.
- **Hardware**: IoT on Raspberry Pi, mostly for vehicles.
- **Study**: mathematics, and Japanese, English and French.

## Find me

[Blog](https://eisukenakanishi.com) · [X](https://x.com/_ask35_) · [YouTube](https://www.youtube.com/@kustomstudio) · [Instagram](https://www.instagram.com/_ask35_/) · [KustomApe, inc.](https://kustomape.com)

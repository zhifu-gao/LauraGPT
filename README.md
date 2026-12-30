<img src="./assets/speech.svg" width="100%" alt="Zhifu Gao · Speech &amp; Audio AI">

<p align="center">
  <a href="https://scholar.google.com.hk/citations?user=x6HfdMAAAAAJ&amp;hl=zh-CN">Google&nbsp;Scholar</a> · <a href="https://qwenaudio.github.io/">Qwen&nbsp;Audio</a> · <a href="https://github.com/modelscope/FunASR">FunASR</a>
</p>

I’m **Zhifu Gao**, a speech researcher at **Alibaba**. I build multilingual speech recognition systems for conversations where people talk over one another, switch languages mid-sentence, and use unfamiliar names.

<!-- metrics:start -->
<a href="https://github.com/LauraGPT/LauraGPT/blob/main/METRICS.md">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/metrics-mobile.svg">
    <img src="./assets/metrics.svg" width="100%" alt="44 papers including preprints and reports, 4,031 Google Scholar citations, 7 core repositories, 67,323 GitHub stars">
  </picture>
</a>

<sub><a href="https://github.com/LauraGPT/LauraGPT/blob/main/METRICS.md">Papers, reports &amp; project stats ↗</a> &nbsp; · &nbsp; Scholar (16 Dec 2026) &nbsp; · &nbsp; GitHub (30 Dec 2026)</sub>
<!-- metrics:end -->

## Recent work

**Qwen-Audio-3.1-ASR** · [Demo](https://qwenaudio.github.io/qwen-audio-3.1-asr/) · [Report](https://arxiv.org/abs/2610.28711)<br>
Our models support 30 languages and 16 Chinese dialects. For recorded conversations, Flash and Next can transcribe overlapping speech with speaker labels and timestamps.

**Fun-ASR** · [Code](https://github.com/QwenAudio/Fun-ASR) · [Nano demo](https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano) · [Report](https://arxiv.org/abs/2509.12508)<br>
We built Fun-ASR for noisy audio and code-switching. It supports streaming transcription and lets users supply names and technical terms as hotwords.

## Selected work

- **[MinMo](https://arxiv.org/abs/2501.06282)** supports full-duplex conversation, so you can interrupt it mid-sentence.
- **[SenseVoice](https://github.com/QwenAudio/SenseVoice)** combines multilingual ASR, emotion recognition, and sound event detection. [Paper](https://arxiv.org/abs/2407.04051)
- **[Paraformer](https://arxiv.org/abs/2206.08317)** predicts the transcript length and decodes tokens in parallel to speed up ASR.

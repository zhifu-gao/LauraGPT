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

**Qwen-Audio-Jev** · [Code](https://github.com/QwenAudio/Qwen-Audio-Jev) · [Demo](https://qwenaudio.github.io/qwen-audio-jev/) · [Report](https://arxiv.org/abs/2610.21614)<br>
Jev can identify a sound, check whether two recordings feature the same speaker, or rate speech quality. A dedicated decision head returns probabilities or a score in a single forward pass.

**Qwen-Audio-3.1-ASR** · [Demo](https://qwenaudio.github.io/qwen-audio-3.1-asr/) · [Report](https://arxiv.org/abs/2610.28711)<br>
Our models support 30 languages and 16 Chinese dialects. For recorded conversations, Flash and Next can transcribe overlapping speech with speaker labels and timestamps.

**Fun-ASR** · [Code](https://github.com/QwenAudio/Fun-ASR) · [Nano demo](https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano) · [Report](https://arxiv.org/abs/2509.12508)<br>
We built Fun-ASR for noisy audio and code-switching. It supports streaming transcription and lets users supply names and technical terms as hotwords.

## Research highlights

**Speech recognition**

- **[FunASR](https://github.com/modelscope/FunASR)** is an open-source toolkit for training and deploying offline and streaming ASR systems. [Paper](https://arxiv.org/abs/2305.11013)
- **[Paraformer](https://github.com/modelscope/FunASR/tree/main/funasr/models/paraformer)** predicts transcript length so it can decode all tokens in parallel. [Paper](https://arxiv.org/abs/2206.08317)

**Audio understanding**

- **[SenseVoice](https://github.com/QwenAudio/SenseVoice)** transcribes speech across languages, recognizes emotions, and detects sounds like laughter and applause. [Paper](https://arxiv.org/abs/2407.04051)
- **[emotion2vec](https://github.com/ddlBoJack/emotion2vec)** uses self-supervised learning to capture emotion in speech at both frame and utterance levels. [Paper](https://arxiv.org/abs/2312.15185)

**Speech synthesis and interaction**

- **[CosyVoice](https://github.com/QwenAudio/CosyVoice)** turns text into speech in a reference speaker’s voice, even across languages. [Paper](https://arxiv.org/abs/2407.05407)
- **[MinMo](https://qwenaudio.github.io/minmo/)** can listen while speaking, so you can interrupt it mid-sentence. [Paper](https://arxiv.org/abs/2501.06282)

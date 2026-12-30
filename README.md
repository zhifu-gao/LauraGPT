<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/speech-mobile.svg">
    <img src="./assets/speech.svg" width="100%" alt="Zhifu Gao · Speech &amp; Audio AI">
  </picture>
</p>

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

<p align="center"><sub><a href="https://github.com/LauraGPT/LauraGPT/blob/main/METRICS.md">Papers, reports &amp; project stats ↗</a><br>Scholar&nbsp;(16&nbsp;Dec&nbsp;2026)&nbsp; · &nbsp;GitHub&nbsp;(30&nbsp;Dec&nbsp;2026)</sub></p>
<!-- metrics:end -->

## Recent work

<h3><img src="./assets/marks/jev.svg" width="36" align="center" alt="">&nbsp; Qwen-Audio-Jev</h3>

Jev can identify a sound, check whether two recordings feature the same speaker, or rate speech quality. A dedicated decision head returns probabilities or a score in a single forward pass.
<br>
<a href="https://github.com/QwenAudio/Qwen-Audio-Jev"><img src="./assets/marks/code.svg" alt="" width="16" align="center">&nbsp;Code</a>&nbsp; &nbsp; <a href="https://qwenaudio.github.io/qwen-audio-jev/"><img src="./assets/marks/demo.svg" alt="" width="16" align="center">&nbsp;Demo</a>&nbsp; &nbsp; <a href="https://arxiv.org/abs/2610.21614"><img src="./assets/marks/report.svg" alt="" width="16" align="center">&nbsp;Report</a>

<h3><img src="./assets/marks/asr.svg" width="36" align="center" alt="">&nbsp; Qwen-Audio-3.1-ASR</h3>

Our models support 30 languages and 16 Chinese dialects. For recorded conversations, Flash and Next can transcribe overlapping speech with speaker labels and timestamps.
<br>
<a href="https://qwenaudio.github.io/qwen-audio-3.1-asr/"><img src="./assets/marks/demo.svg" alt="" width="16" align="center">&nbsp;Demo</a>&nbsp; &nbsp; <a href="https://arxiv.org/abs/2610.28711"><img src="./assets/marks/report.svg" alt="" width="16" align="center">&nbsp;Report</a>

<h3><img src="./assets/marks/fun.svg" width="36" align="center" alt="">&nbsp; Fun-ASR</h3>

We built Fun-ASR for noisy audio and code-switching. It supports streaming transcription and lets users supply names and technical terms as hotwords.
<br>
<a href="https://github.com/QwenAudio/Fun-ASR"><img src="./assets/marks/code.svg" alt="" width="16" align="center">&nbsp;Code</a>&nbsp; &nbsp; <a href="https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano"><img src="./assets/marks/demo.svg" alt="" width="16" align="center">&nbsp;Nano&nbsp;demo</a>&nbsp; &nbsp; <a href="https://arxiv.org/abs/2509.12508"><img src="./assets/marks/report.svg" alt="" width="16" align="center">&nbsp;Report</a>

## Research highlights

<p><img src="./assets/marks/recognition.svg" width="21" align="center" alt="">&nbsp; <strong>Speech recognition</strong></p>

- **[FunASR](https://github.com/modelscope/FunASR)** is an open-source toolkit for training and deploying offline and streaming ASR systems.&nbsp;<sup>[Paper&nbsp;↗](https://arxiv.org/abs/2305.11013)</sup>
- **[Paraformer](https://github.com/modelscope/FunASR/tree/main/funasr/models/paraformer)** predicts transcript length so it can decode all tokens in parallel.&nbsp;<sup>[Paper&nbsp;↗](https://arxiv.org/abs/2206.08317)</sup>

<p><img src="./assets/marks/understanding.svg" width="21" align="center" alt="">&nbsp; <strong>Audio understanding</strong></p>

- **[SenseVoice](https://github.com/QwenAudio/SenseVoice)** transcribes speech across languages, recognizes emotions, and detects sounds like laughter and applause.&nbsp;<sup>[Paper&nbsp;↗](https://arxiv.org/abs/2407.04051)</sup>
- **[emotion2vec](https://github.com/ddlBoJack/emotion2vec)** uses self-supervised learning to capture emotion in speech at both frame and utterance levels.&nbsp;<sup>[Paper&nbsp;↗](https://arxiv.org/abs/2312.15185)</sup>

<p><img src="./assets/marks/interaction.svg" width="21" align="center" alt="">&nbsp; <strong>Speech synthesis and interaction</strong></p>

- **[CosyVoice](https://github.com/QwenAudio/CosyVoice)** turns text into speech in a reference speaker’s voice, even across languages.&nbsp;<sup>[Paper&nbsp;↗](https://arxiv.org/abs/2407.05407)</sup>
- **[MinMo](https://qwenaudio.github.io/minmo/)** can listen while speaking, so you can interrupt it mid-sentence.&nbsp;<sup>[Paper&nbsp;↗](https://arxiv.org/abs/2501.06282)</sup>

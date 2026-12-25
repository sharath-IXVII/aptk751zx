---
license: apache-2.0
base_model: maya-research/maya2-native
pipeline_tag: text-to-speech
language: [as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te]
tags: [gguf, llama.cpp, rocmfpx, tts, text-to-speech, indic, mimi, strix-halo, vulkan]
---

# Maya2 Native GGUF

> **New:** [DeepSeek-V4.1-Flash-1214 for Strix Halo (128 GB)](https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF) runs at about 21 tokens per second on a 128 GB Strix Halo, measured by the community. With vision and MTP.

GGUF files of [maya-research/maya2-native](https://huggingface.co/maya-research/maya2-native), a multilingual Indic text-to-speech model, for the [ROCmFPX](https://github.com/HV3002/ROCmFPX) fork of llama.cpp. The runtime is native C++ (ggml): no Python, no PyTorch. It works on CPU, Vulkan (AMD Strix Halo and other GPUs) and CUDA.

## Files

| File | Size | What it is |
|---|---|---|
| `Maya2-Native-Q8_0_ROCMFPX.gguf` | 1.9 GB | backbone, ROCmFPX 8-bit (recommended on AMD) |
| `Maya2-Native-Q6_K_ROCMFPX.gguf` | 1.5 GB | backbone, ROCmFPX 6-bit |
| `Maya2-Native-Q4_0_ROCMFP4_STRIX_O8.gguf` | 1.3 GB | backbone, ROCmFP4-FAST 4-bit for Strix Halo, attention and output 8-bit |
| `Maya2-Native-BF16.gguf` | 3.6 GB | backbone, full precision |
| `mmproj-Maya2-Native-BF16.gguf` | 1.5 GB | depth decoder + Mimi audio decoder, full precision |
| `mmproj-Maya2-Native-Q8_0.gguf` | 0.8 GB | depth decoder + Mimi audio decoder, 8-bit (recommended) |

You need one backbone file and one mmproj file. The three ROCmFPX backbones (added 20 November) carry small per-tensor scales and need the ROCmFPX fork.

## Run

Build ROCmFPX (Vulkan example):

```sh
git clone https://github.com/HV3002/ROCmFPX && cd ROCmFPX
cmake -B build -DGGML_VULKAN=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --target llama-tts -j
```

Speak:

```sh
build/bin/llama-tts -m Maya2-Native-Q8_0_ROCMFPX.gguf -mm mmproj-Maya2-Native-Q8_0.gguf -ngl 99 \
    --tts-lang hi -p "{Vaidehi}: नमस्ते, आज मौसम बहुत अच्छा है।" --output out.wav
```

- Languages (`--tts-lang`): `en hi bn ta te kn ml mr gu pa or as`
- Voices (start the prompt with `{Name}:`): Ahana, Vaidehi, Malini, Charvi, Jahnavi, Anirban, Nakul, Vasant, Siddhant, Satvik, Abhay, Nivedita, Ishwari, Ritvik, Vrinda, Sreekar, Kayal, Shaunak, Akshat, Tanushree. Default: Ahana.
- `-s <seed>` gives the same audio every time.

## How close is it to the original?

The Q8_0 and Q4_K_M rows below are the stock files that were here before 20 November. Checked against the PyTorch reference with the same codes fed in (teacher forcing), English test sentence, 54 frames:

| Backbone / mmproj | backbone logits cos | depth logits cos | audio cos | top choice matches |
|---|---|---|---|---|
| F32 / F32 | 0.9999998 | 0.9999999 | 0.9999999 | 55 / 55 |
| BF16 / BF16 | 0.999997 | 0.99999 | 0.9999995 | 55 / 55 |
| Q8_0 / Q8_0 | 0.9997 | 0.9995 | 0.99999 | 54 / 55 |
| Q4_K_M / Q8_0 | 0.986 | 0.994 | 0.99999 | 50 / 55 |

Whisper transcribes the free-running output of every quant word for word in English. Hindi output was checked with three seeds.

ROCmFPX backbones (20 November, mmproj Q8_0, seed 1, CPU): Whisper small heard two English sentences word for word from the BF16, 6-bit and 4-bit Strix files. From the 8-bit file it heard "With a quick brown fox" instead of "The quick brown fox" (2 of 37 words); the speech is sampled, so a different file gives different samples even with the same seed. The teacher-forcing table above was not repeated for the ROCmFPX files yet.

Speed on an NVIDIA GB10 (CUDA, Q4_K_M): about 40 frames per second, 3.2 times faster than real time (the model makes 12.5 frames per second of audio). Strix Halo Vulkan numbers come from the community, please share yours.

## How it works

- **Backbone** (Qwen3, 28 layers): reads the text and predicts code 0 of each audio frame
- **Depth decoder** (44 small transformer layers in 11 groups): predicts codes 1 to 31 of the frame
- **Mimi** (kyutai): turns the 32 codes per frame into 24 kHz audio

The sampling settings and the stop rule follow the reference engine.

## Credits and licenses

- Model: [maya-research/maya2-native](https://huggingface.co/maya-research/maya2-native), Apache 2.0
- Audio decoder: [kyutai/mimi](https://huggingface.co/kyutai/mimi), CC-BY 4.0
- Runtime: [ROCmFPX](https://github.com/HV3002/ROCmFPX), built on [llama.cpp](https://github.com/ggml-org/llama.cpp) (MIT)

# task3.py
# 基于F5-TTS的零样本语音合成

import torch
from src.f5_tts.api import F5TTS


def main():
    # 1. 初始化模型
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"[INFO] 使用设备: {device}")

    tts = F5TTS(model_type="F5-TTS", device=device)

    # 2. 读取参考音频和文本
    # 请确保你的参考音频文件在同级目录
    ref_audio_path = "../1.mp3"
    print(f"[INFO] 参考音频路径: {ref_audio_path}")

    # 读取任务2生成的文本
    with open("../translated_optimized.md", "r", encoding="utf-8") as f:
        text = f.read().strip()[:1000]
    print(f"[INFO] 文本长度: {len(text)} 字")

    # 3. 执行零样本语音合成
    print("[INFO] 正在生成音频...")
    wav, sr, _ = tts.infer(
        ref_file=ref_audio_path,
        ref_text="",
        gen_text=text,
        file_wave="../clone_voice_output.wav",
        speed=1.0
    )

    print("[INFO] 音频生成完成！")
    print(f"[INFO] 输出文件已保存为: clone_voice_output.wav")


if __name__ == "__main__":
    main()
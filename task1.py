import whisper
import os

# 👇 这行必须加！替换成你自己的路径
os.environ["PATH"] += os.pathsep + r"C:\Users\Administrator\Desktop\ffmpeg-8.1-essentials_build\bin"

def whisper_transcribe(audio_path, output_md="transcript.md", model_size="small"):
    """
    用 Whisper 转写音频，并生成带时间戳的 Markdown 文件
    :param audio_path: 你的 m4a 文件路径
    :param output_md: 输出的 MD 文件路径
    :param model_size: whisper 模型大小（base/small/medium/large）
    :return: 转写的纯文本
    """
    # 加载模型
    model = whisper.load_model(model_size)
    print(f"[1/3] 正在加载 Whisper 模型：{model_size}")

    # 转写音频
    print(f"[2/3] 正在转写音频：{audio_path}")
    result = model.transcribe(audio_path, verbose=True)

    # 生成 Markdown 文件
    with open(output_md, "w", encoding="utf-8") as f:
        f.write("# 课程音频转写结果（英文）\n\n")
        f.write(f"**音频文件：** {os.path.basename(audio_path)}\n")
        f.write(f"**转写时间：** {result['segments'][-1]['end']:.2f} 秒\n\n")
        f.write("---\n\n")
        for seg in result["segments"]:
            start = seg["start"]
            end = seg["end"]
            text = seg["text"].strip()
            # 格式化时间戳
            start_str = f"{int(start//3600):02d}:{int((start%3600)//60):02d}:{int(start%60):02d}"
            end_str = f"{int(end//3600):02d}:{int((end%3600)//60):02d}:{int(end%60):02d}"
            f.write(f"[{start_str} - {end_str}] {text}\n\n")

    print(f"[3/3] 转写完成，MD 文件已保存到：{output_md}")
    return result["text"]

if __name__ == "__main__":
    # 你的音频文件路径
    AUDIO_FILE = r"C:\Users\Administrator\Desktop\项目四\斯坦福llm01.m4a"
    # 执行转写
    original_text = whisper_transcribe(AUDIO_FILE)
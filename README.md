# Muse 视频生成 skill

用 Muse 生成多段拼接写实视频的制作方法：提示词纪律、人物/场景/灯光/氛围锚点、
表情约束、色调统一、运镜与衔接设计、逐段自查。

- `SKILL.md` — skill 本体（流程与全部约束）
- `references/cathedral-wedding-prompt-pack.md` — 完整实例：
  大教堂婚礼 60 秒成片的总体设定与六幕提示词全文

核心原则：人物一致性高于视觉炫技，动作准确性高于复杂运镜，真实自然高于夸张表演。

有剪后帧数时，可运行 `python scripts/check_cuts.py --fps 24 --frames 48 72 --overlaps 12 --target-frames 108` 核对总时长和抽帧位置；只做离线计算，不生成视频或消耗额度。

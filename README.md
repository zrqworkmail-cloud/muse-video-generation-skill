# Muse 视频生成 Skill

用于 Muse 多段写实视频的导演式制作工作流：从项目状态、全片视觉设定、分镜与锚点，到分层提示词、生成、连续性审查和最终交付。

## 核心原则

**人物一致性高于视觉炫技，动作准确性高于复杂运镜，真实自然高于夸张表演，实际生成结果高于提示词自我感觉。**

## 文件结构

- `SKILL.md` — 主入口、制作流程和专业模块路由。
- `references/shot-design.md` — 镜头设计、动作预算、运镜和接镜。
- `references/anchor-system.md` — 人物、服装、场景、光线和道具锚点。
- `references/cinematic-realism.md` — 人物、材质、光线、摄影和物理真实感。
- `references/continuity-qc.md` — 连续性、关键帧审查、问题分级和交付检查。
- `references/prompt-engineering.md` — T2V / I2V 分层提示词工程。
- `references/muse-capabilities.md` — Muse 能力核验与实测记录。
- `references/cathedral-wedding-prompt-pack.md` — 大教堂婚礼 60 秒完整实例。
- `anchors/` — 人物和场景参考图；索引与状态见 `anchors/README.md`。
- `SOURCES.md` — 外部方法参考及采用边界。
- `CHANGELOG.md` — 版本变更记录。

## 使用原则

1. 新项目先确定全片设定和镜头设计，再开始生成。
2. 续作先读取现有项目记录，保留已确认内容。
3. 锚点状态不明时先核验，不因文件存在就默认批准。
4. 新模型能力和参数先查官方资料或做小样验证。
5. 最终交付必须检查真实导出文件，不能只看提示词或单张预览。

## V2

V2 在独立分支 `upgrade/muse-video-generation-v2` 开发，保留原有婚礼提示词包和锚点图片；主分支未修改。详见 [CHANGELOG.md](CHANGELOG.md)。

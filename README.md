# 达人寄样跟进模板 Skill

一套跑通的 TikTok 达人寄样跟进流程：循环流程（同意寄样→运单→到达卖点→发视频则投流码+优化方案；没发视频则催促→发了回到投流码+优化方案、没发换一套语气再催，循环）、每日四查（运单/主页/样品单全名单/广告表作品ID对账）、视频解析打分、无邮箱私信清单、网页版汇报。

## 怎么用

1. 把整个文件夹放进你的 skills 目录（或直接把 SKILL.md 给你的 AI 助手读）。
2. 全局替换占位符：
   - `{{brand}}` 品牌名
   - `{{product}}` 产品名（多产品每个产品一份卖点口径）
   - `{{whatsapp}}` 团队 WhatsApp 号码
   - `{{creator_email}}` 发件邮箱
   - `{{timezone}}` 达人时间时区（美西 UTC-8 / 美东 UTC-5 等，统一标注）
   - `{{hook_a/b/c}}` 三个视频钩子、`{{bonus_block}}` 阶梯奖金数字、`{{deadline_days}}` 交视频天数
3. 准备素材：卖点图、说明图、三钩子 Brief PDF（带版本号文件名），参考视频链接。
4. 复制 `templates/tracker-template.xlsx` 当跟踪表，每天更新。

## 每日节奏示例（可改）

- 08:30 开始检查：运单送达、等视频/催促中达人主页、样品单全名单、广告表对账、收件箱回复
- 10:30 汇报：网页版进度（阶段排序、搜ID、点行高亮、下载Excel按钮）+ 新视频解析打分 + 优化方案发送状态
- 16:30 私信清单：无邮箱达人照表私信（运单号/卖点/投流码+方案全文）
- 运单邮件可单独定在达人时区早上发（如美西 08:00）

生成网页版：`python3 scripts/make-progress-web.py tracker.xlsx creator-progress-web.html`
下载按钮是 blob 方式在页面内生成 Excel，不依赖外链；聊天预览里可能被拦，完整页面打开可下，交付前自己点一遍。

## 文件

- `SKILL.md` — 流程与规则（给 AI 助手读）
- `templates/email-templates.md` — 模板 A–E（含 E2 换语气催促）、阶梯奖金、优化方案（英文）
- `templates/tracker-template.xlsx` — 进度反馈/无邮箱/新视频解析/私信清单四表（假数据示例）
- `scripts/make-progress-web.py` — 网页版汇报生成器

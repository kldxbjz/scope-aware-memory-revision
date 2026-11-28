# AI usage：项目辅助使用记录

更新日期：2026-11-28。用途：集中保存 AI 辅助情况，供团队在论文末尾编写 AI Usage 时核实和汇总。`AI usage.md` 是主记录，`AI usage.txt` 是同内容副本。

这份记录不替代实验方法和研究结果。论文正文只写研究内容；辅助工具、参与方式、使用边界和待确认事项在这里集中记录。历史方法文档中的数据来源和审核过程仍属于实验溯源，不能通过删除事实把辅助审核描述成完全独立的人工审核。

## 1. 记录覆盖范围与证据等级

本记录覆盖本次对话中可确认的项目辅助，以及当前仓库明确记载的团队使用情况。无法看到队友全部工具历史，因此不能声称已经穷尽整个团队的所有 AI 使用。

- **本次实际完成**：当前 Codex 会话直接执行，且有输出文件或测试结果。
- **对话与仓库可核验**：此前交流及已有文件能支持其存在；不等于重放过所有过程。
- **团队／草稿记载**：来自队友提交或草稿陈述，尚未独立核验每个步骤。
- **建议但未执行**：不能写成已经完成的实验、数据审核或模型调用。

辅助工具：OpenAI Codex 桌面应用／本会话。精确后端模型版本未向本会话暴露，不填写推测的 GPT 版本。本次主要使用 `academic-research-suite` 的研究规划流程，以及调试、测试和完成验证相关技能；技能是辅助工作流程，不是独立的人工研究者。

研究中被训练和评测的 Qwen3 模型属于**实验对象**。它们的模型版本、训练和推理设置应保留在方法部分，不与“用 AI 帮研究者写代码／做分析”的披露混为一谈。

## 2. 可核实的辅助事项

| 事项 | 辅助方式与产物 | 状态与边界 |
|---|---|---|
| 研究规划与中期检查 | 阅读实验计划、进展、仓库材料，讨论假设、短板、补充对照和论文结论；协助形成中期 update 与后续实验建议 | 对话与仓库可核验；建议不等于已经实施，研究判断仍需作者确认 |
| 相关工作检索与理解 | 协助寻找、阅读和归纳相关研究，讨论可借鉴的评测方法 | 此前对话记录；不能据此声称论文每条引文均已由人核验，最终引文核查应由团队确认 |
| A/B 实验建议 | 提出直接读历史基线 A，以及固定已写记忆、只改展示的 B；说明内容、展示、顺序和 ID 等可能影响 | 建议和代码／结果已在仓库出现；具体实验运行由队友完成，不能记为 Raina 独立实现和运行全部实验 |
| 外部验证建议 | 建议 MemSyco-Bench 的外部读取诊断，讨论官方答案与自动评判的使用 | 仅是建议；本次没有运行该外部诊断，也没有新增外部结果 |
| 类别审核准备 | 协助整理原 60 条类别审核数据、中文说明、分工、翻译及备用 60 条包 | 对话与文件可核验；备用包不等于已完成第二批 60 条人工标签 |
| Raina 的类别判断辅助 | Raina 在对话中就若干类别边界咨询 AI，例如一次性请求、长期例外、默认更新与例外修订 | 已发生；Raina 的 60 条不能称为完全无辅助人工标注，也不能断言整个过程完全双盲 |
| 两份类别标签对比与归档 | 按已有文件计算 Raina 与 A 的分歧，记录 C 的裁决，整理最终标签和 GitHub 记录 | 自动比较与文档辅助；没有凭空生成 A/C 的人工投票 |
| 翻译与材料整理 | 协助翻译标注包、个别对话和说明，整理项目资料与分享文档 | 对话／现有文件可核验；英文实验原始数据与翻译副本应区分 |
| 实验结果解释 | 阅读已有结果，解释 CRUD、scope-aware、写入器与答题器、成本、基线和对照；识别不能支持的结论 | 辅助解释，不能作为独立实验或因果证据 |
| 错误归因准备 | 整理两组各 40 条固定错误样本的中文导航、说明、初始偏好与完整可见历史 | `project/error_attribution_2026-11-26` 是准备包；其中空白人工模板不代表已完成人工归因 |
| 80 条错误归因 | 阅读现有样本、原始答复、当前／gold 记忆和截至该题的事件，逐条填写主类别、解释、证据 ID、主观把握和辅助标记 | **本次实际完成；单个 AI 审阅，不是双人独立人工归因**。细节见第 4 节 |
| 检查程序修复 | 复现并修复 `bigreader_check.py` 打印 FAILED 仍返回 0 的问题；新增 3 个 CPU CLI 回归测试 | **本次实际完成**。没有重新运行训练或模型推理，详见第 5 节 |
| 文档与仓库维护 | 整理 Markdown、JSON、使用记录及可复查的提交文件 | 辅助编程与写作；最终作者署名、贡献陈述和采用哪些结论由团队负责 |

## 3. 已有 60 条类别审核：不要与本次 80 条归因混淆

仓库记录见 `annotations/label_audit/`、`docs/analysis.md` 和该目录的仲裁说明。

- Raina 与 A 标的是**相同的 60 条事件类别**，不是两批各 60 条。
- 两份原始标签一致 58/60，Cohen’s κ 为 0.96。Raina 与生成类别一致 58/60，A 为 60/60。
- Raina 报告 C 已核查分歧并支持 A；最终标签采用 A。C 的确认记录不是 C 独立填写的第三份完整标签文件，不得如此描述。
- Raina 在本对话就部分条目咨询了 AI。保留这一事实；不要声称全部类别审核均无辅助、完全双盲。
- 第二份标签与仲裁记录在主测试运行之后补充，不能改写成测试前已全部完成。
- 最终 60/60 与生成类别一致，只说明该批类别审核结果；不是所有时间线、值、适用情境、日期及 QA 标准答案均已人工验证。
- 这些一致率与 κ **不能借给本次 80 条错误归因使用**。

## 4. 本次 80 条错误归因的具体使用记录

日期：2026-11-28。审阅者标识：`AI_Codex`；精确后端版本：`not_exposed`。没有调用外部付费 LLM API；判断由本会话完成。

输入来源固定为仓库提交 `10e4a95dba231d0656709d24609abdd60e46d3af` 中的：

- `annotations/error_analysis/sample_scope.json`：从 SFT seed-0 的 275 道计分错误中固定抽取 40 道。
- `annotations/error_analysis/sample_crud.json`：从同一 run 的 332 道计分错误中固定抽取 40 道。
- `training/scope_revision_v1/data/test.jsonl`：用于核对完整对话、初始偏好、事件及问题时点。
- `docs/analysis.md`：原定错误类别与首个适用项规则。

这些抽样文件早于本次归因存在。本次没有根据想要的结论重抽样。两组各自抽样，不是 40 对相同问题；同一时间线及其构造对照可能多次出现。

实际流程：

1. 读取 80 条的原问题、选项、gold、原始答复、保存预测和实际记忆。
2. 对照同一时点的 gold 记忆和此前事件。只使用当时已发生的对话，不用未来内容解释当前问题。
3. 按首个适用类别判断：`data` → `executor_rejection` → `action` → `reader_matching` → `answer_reasoning` → `other`。每题只写一个主类别；只看与本题有关的记忆错误。
4. 使用本地辅助脚本展开证据，调用现有规则读取器作为辅助核对。**标签不是由规则读取器批量自动生成**；例如 C17 的非标准句式不被规则读取器识别，但语义仍可读，未机械判为写入错误。
5. 逐条写中文说明、记录 ID、事件 ID、主观 high/medium/low 把握及可重叠的细分标记。复核全部 ID、条数和允许类别后生成汇总。

原计划是两个人独立标注、讨论分歧并报告一致率。本次按用户要求改成**单个 AI 对已有错误的探索性归因**，没有执行原计划的双人人工流程。没有第二份独立标签，未计算一致率或 κ。也没有把当前归因写成“人工金标准”。

主类别统计：Scope 为 action 7、reader_matching 8、answer_reasoning 22、other 3；CRUD 分别为 8、3、27、2。两组的 data 与 executor_rejection 均为 0，仅表示这 80 条中没有如此归类，不代表整体不存在此类问题。每组 35 条高把握、5 条中等把握，把握程度不是校准概率。

归因存在可识别的限制：

- 审阅者看到了正确答案、方法名称和全部证据，因此不是盲审；可能受期望、方法标签和既有解释影响。
- 少数题无法唯一分开“别名对应失败”和“最终答案推理失误”，已保留中等把握与说明，不能把精细比例当成确定机制。
- S01/S07/S38/C32 是格式或评分匹配疑点，C32 还漏了音调限定；C07 回复未完成。**没有据此修改原 QA 分数、gold 或数据**。
- 同一位 AI 也协助解释过项目，不具备独立外部评审身份；本次结果只能作为描述性诊断，不能新增“Scope 写入优于 CRUD”的因果结论。
- 这些文件不进入 SFT 训练标签，不用于选择新模型或调参，也不替代原类别审核的人工标签。

产物：

- `annotations/error_analysis/labels_scope_AI_Codex.json`
- `annotations/error_analysis/labels_crud_AI_Codex.json`
- `annotations/error_analysis/attribution_evidence_AI_Codex.json`
- `annotations/error_analysis/attribution_cases_2026-11-28.md`
- `results/error_attribution_2026-11-28.json`
- `results/error_attribution_summary_2026-11-28.md`

原始样本、原人工空模板、先前 60 条审核标签和主测试分数均保留。

## 5. 本次代码辅助与验证

问题：`training/sft/bigreader_check.py` 原先在检测到异常时打印 `PIPELINE CHECKS FAILED`，但进程仍可能以 0 退出，外部调度可能误认为成功。

修改：在完成检查并输出汇总后，执行 `sys.exit(1 if problems else 0)`；通过为 0，失败为 1。未改变模型、数据或实验设置。

测试文件：`tests/test_bigreader_check.py`，通过临时目录中的小型真实 CLI 输入验证三种情况：完整有效输入返回 0；缺少作业日志返回 1；目标与来源的 episode 内容不一致返回 1。没有调用模型，也不依赖 GPU。

验证过程：先看到修复前两个失败案例仍返回 0；修复后新增用例通过。完整执行 `python -X utf8 -m unittest -v`，共运行 77 个测试，结果 `OK (skipped=1)`；一项因当前 Windows 环境不能创建所需符号链接而跳过。

首次完整测试还发现 checkout 的 CRLF 换行导致已有挑战集重建字节比较失败；本地将三个相关文件恢复为 HEAD 的原始 LF 字节后通过。没有重新生成挑战数据、修改其内容或更换标签；发布仅包含检查器修复与新测试，不包含数据更改。

本次**没有**运行较大读取器的 test/challenge，没有再次运行 A/B、训练或问答推理。仓库已经存在的较大读取器报告保留，其运行应由实际执行的队友记录。

## 6. 团队／草稿已有记载，仍需队友确认

以下来自 `report/main.tex`、仓库方法文档和已有结果，不等于当前会话亲自执行或逐项验证：

| 已有记载 | 最终 AI Usage 前需要补充 |
|---|---|
| 主数据的场景／措辞 banks 由 GPT（Codex）辅助撰写，再由程序构造时间线 | 实际工具及版本、提示词、人工修改和接受／删除流程；不能把所有 920 段说成人工对话 |
| 24 个 challenge episode 由 Claude 起草，另两个实例检查 166 个事件类别 | 具体模型版本、提示词、是否真正隔离、审核范围和人工参与；这是模型检查，不是两名人工标注 |
| AI 编程助手参与实现、调试、作业执行辅助与报告起草 | 各队友实际用了什么工具、对应模块和人工核对方式；不能归为某一作者独立完成全部代码 |
| 草稿含“every citation was checked against its source” | 由作者逐条确认是否真的完成及由谁核验；当前会话不为全部引文真实性背书 |

草稿末尾原有的 `Use of AI tools` 段落可作为最终章节的素材，但不足以替代上面的具体记录。本次不向论文正文增加分散的辅助说明；提交前团队应统一使用此文件核实后，在论文最后编写 AI Usage。

## 7. 最终披露前的核对清单

- [ ] 两位队友补充其全部相关 AI 工具、实际版本及用途；未知项保留未知，不猜测。
- [ ] 核对研究构思、代码、合成数据、标签检查、翻译、写作各环节的参与范围。
- [ ] 明确 60 条类别审核含 Raina 的 AI 咨询，以及 C 的裁决目前来自 Raina 的确认记录。
- [ ] 明确 80 条错误归因由单个 AI 完成，没有双人独立人工审核和 κ。
- [ ] 若采用错误归因结果，将原论文中的“双人人工归因待完成”改成与实际方法一致的描述，不能直接填入虚假的人工一致性数据。
- [ ] 核实所有论文数字对应的原始结果文件，并由作者核查引用和最终措辞。
- [ ] 由各作者确认自己的贡献和课程／投稿披露要求；不要将这份工作记录原样视为已经确认的作者声明。

## 8. 英文披露素材（核实后再使用）

We used OpenAI Codex to assist with research planning, repository and result inspection, preparation and translation of annotation materials, code debugging and testing, and drafting and revising project documents. One human annotator consulted an AI assistant on some items in the 60-event category audit; this audit should not be described as entirely unaided. A separate exploratory error attribution of 80 previously sampled incorrect answers was completed by a single Codex reviewer using the saved conversations, memories, policy outputs, and answer traces. This attribution was not independently verified by two human annotators, and no inter-annotator agreement was computed for it. The original evaluation scores, reference answers, and training labels were not changed. Tool versions, the teammates' additional assistance, and the reported use of GPT/Codex and Claude for data authoring and checking remain to be confirmed by the authors before submission.

这是待核实素材，不是已完成的全团队声明。后续新增使用继续追加到本文件，并同步 txt 副本。

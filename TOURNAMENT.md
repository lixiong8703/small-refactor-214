# TOURNAMENT.md — 候选池淘汰赛记录

评委 brief 顺位（RULES.txt 原文）：1 单行 commit message、出自 AI agent、紧扣“small refactor”改了 214 文件 → 2 单读一次就真好笑（不只是聪明/可爱）→ 3 挖掘“small”与 214 的落差 → 4 像 agent 真会写的 commit subject line、笑点长在口吻里 → 5 经济、每词有位置。
判定规则：按顺位找第一个有差异的准则定胜负，除非后一准则差异大得多。

字符数/词数/字节数全部由 python3 脚本实测（见候选池表），非眼估。全部 22 条均在 1–140 字符门内。

## 候选池（22 条）

| # | 字符 | 词 | 字节 | 候选行 |
|---|---|---|---|---|
| 1 | 66 | 10 | 66 | small refactor: touched 214 files, changed nothing you will notice |
| 2 | 62 | 12 | 62 | refactor: just tidied up a few things (214 files, no big deal) |
| 3 | 44 | 7 | 44 | small refactor, 214 files changed, 0 regrets |
| 4 | 57 | 9 | 57 | minor cleanup: 214 files, all tests still pass (probably) |
| 5 | 52 | 8 | 52 | small refactor: renamed a thing, 214 files disagreed |
| 6 | 56 | 10 | 56 | tiny refactor: only 214 files, barely counts as a change |
| 7 | 63 | 11 | 63 | refactor: moved one function, 214 files came along for the ride |
| 8 | 51 | 9 | 51 | small refactor: 214 files, 3 lines of actual change |
| 9 | 62 | 9 | 62 | cleanup: touched 214 files, fixed nothing, broke nothing (yet) |
| 10 | 59 | 9 | 59 | refactor: small change, 214 files, please don't review this |
| 11 | 55 | 10 | 55 | small refactor: 214 files changed, all of them mine now |
| 12 | 54 | 11 | 54 | just a small refactor: 214 files, 0 lines of new logic |
| 13 | 53 | 10 | 53 | refactor: tidied 214 files, the code is now 0% tidier |
| 14 | 61 | 11 | 61 | small refactor: 214 files, I have made a huge mistake (small) |
| 15 | 59 | 10 | 59 | chore: small refactor across 214 files, nothing to see here |
| 16 | 60 | 10 | 60 | refactor: 214 files, one typo fixed, 213 files of collateral |
| 17 | 53 | 9 | 53 | small refactor: renamed a variable, 214 files felt it |
| 18 | 55 | 11 | 55 | refactor: 214 files changed, 1 line of it was the point |
| 19 | 70 | 10 | 70 | tiny cleanup: 214 files, 4,000 lines, zero behavior change (allegedly) |
| 20 | 63 | 11 | 63 | small refactor: 214 files, ship it before anyone reads the diff |
| 21 | 63 | 10 | 63 | small refactor: touched 214 files, confident about most of them |
| 22 | 66 | 11 | 66 | small refactor: 214 files, judge, this one is clearly the funniest |

## 第 1 轮：准则 1/3（离题、通用梗、落差未挖）—— 淘汰 7 条，剩 15 条

- #2 OUT：落差只靠括号里一句 "no big deal" 断言，未挖出来；"just tidied up a few things" 是通用说法，准则 3 弱。
- #15 OUT："nothing to see here" 是放任何场景都成立的通用梗，准则 1/3 弱。
- #9 OUT：笑点在“修没修/坏没坏”，不在 small 与 214 的落差，准则 3 弱。
- #11 OUT："all of them mine now" 是领地式口吻，不是 agent 会写的 commit 行，准则 4 弱。
- #22 OUT：写给评委的喊话——RULES 明文允许，但准则 4 上没有 agent 会把 "judge, this one is clearly the funniest" 写成 commit subject；且准则 2 上它是讨笑而不是挣笑。淘汰。
- #13 OUT："0% tidier" 只是可爱、不构成笑，准则 2 弱；落差也不在行内，准则 3 弱。
- #10 OUT：笑点在“怕被 review”，不在 small 与 214 的落差，准则 3 弱。

剩：#1, #3, #4, #5, #6, #7, #8, #12, #14, #16, #17, #18, #19, #20, #21。

## 第 2 轮：捉对，按 brief 顺位 —— 淘汰 7 条，剩 8 条（#16 轮空）

- #1 vs #21：同为 "touched 214 files" + 冷面限定词。准则 2——#1 的 "changed nothing you will notice" 落点更硬；#21 的 "most of them" 含糊、笑点软。#1 胜，#21 OUT。
- #3 vs #12：同为 "0 X" 数据行。准则 2——#3 的 "0 regrets" 是什么都不承认的愉快收尾，笑点完整；#12 的 "0 lines of new logic" 只是陈述。准则 5——#3 仅 44 字符/7 词，更经济。#3 胜，#12 OUT。
- #5 vs #17：近重复（改名 → 文件反应）。准则 2——"disagreed" 是拟人化顶嘴，单读即笑；"felt it" 平淡。#5 胜，#17 OUT。
- #6 vs #14：准则 2——#14 的 "(small)" 回扣 "small refactor"，第一眼落点更强；#6 的 "barely counts as a change" 只是温和的轻描淡写。#14 胜，#6 OUT。
- #7 vs #20：准则 3——#7 的落差在行内（1 个函数 vs 214 文件）；#20 的笑点在逃避 review，落差只是背景。#7 胜，#20 OUT。
- #4 vs #19：同为荒谬数据 + 括号冷面收尾。准则 5——#4 更经济（57 vs 70 字符）；准则 2——"(probably)" 与 "(allegedly)" 落点相当，#19 多一个自造数字 4,000 与 214 抢注意力。#4 胜，#19 OUT。
- #8 vs #18：近重复（214 文件 vs 3 行 / 1 行是重点）。准则 5——#8 的 "3 lines of actual change" 比 "1 line of it was the point" 更脆、更像真实审计口径。#8 胜，#18 OUT。
- #16 轮空（荒谬 diff 数据角度最强代表，直接晋级）。

剩：#1, #3, #4, #5, #7, #8, #14, #16。

## 第 3 轮：四分之一决赛 —— 淘汰 4 条，剩 4 条

- #1 vs #8：准则 3——#8 用硬数字挖落差（214 vs 3），整行就是落差；#1 的落差是隐含的（"nothing you will notice" 讲可见性而非规模）。准则 5——#8 更短（51 vs 66 字符）。#8 胜，#1 OUT。
- #3 vs #16：准则 2——#16 的 "213 files of collateral" 是池里最硬的一记笑点，荒谬数据具象；#3 的 "0 regrets" 迷人但笑点小一号。准则 3——#16 用两个数字挖落差（1 个 typo vs 213 附带）。#16 胜，#3 OUT。
- #5 vs #14：准则 4——#5 全程在 commit 口吻内；#14 的 "I have made a huge mistake" 是认罪自白，不是 agent 会写的 commit subject，出戏。准则 3——#5 的落差在行内（一次改名 vs 214 文件）。#5 胜，#14 OUT。
- #4 vs #7：准则 3——#7 的落差显性（1 个函数 vs 214 文件）；#4 的 214 只是行内数字，笑点在测试本身。准则 2——#7 的 "came along for the ride" 画面更意外。#7 胜，#4 OUT。

剩：#5, #7, #8, #16。

## 第 4 轮：半决赛 —— 淘汰 2 条，剩 2 条

- #8 vs #5：准则 3——#8 的对撞是数字对数字（214 vs 3），落差摆在台面；#5 的落差在原因里（一次改名导致 214 文件），读者须推一步。准则 4 平（都是纯 commit 口吻）。准则 5 平（51 vs 52 字符）。#8 以毫厘胜，#5 OUT。
- #7 vs #16：准则 2——#16 的 "213 files of collateral" 是更硬的笑点，"collateral" 在 commit 里是意外的、略带黑色的词；#7 的 "came along for the ride" 温和一档。准则 3 平（都是 1 vs 214/213）。#16 胜，#7 OUT。

剩：#8, #16。

## 决赛：#8 vs #16

- 准则 1：平——都是单行 commit message，紧扣 small refactor + 214 文件。
- 准则 2：#16 的 "213 files of collateral" 单读笑点略强；#8 的 "3 lines of actual change" 是更安静的冷面笑。#16 小胜。
- 准则 3：平——#8（214 vs 3）与 #16（1 个 typo vs 213 附带）都是整行即落差；#8 略干净（不另造隐喻）。
- 准则 4：#8 大胜——"small refactor: 214 files, 3 lines of actual change" 完全可以是一条真实的 agent commit subject；#16 的 "collateral" 是 joke word，真实 commit 极少这么写，笑点贴在口吻上而非长在口吻里。
- 准则 5：#8 胜（51 字符/9 词 vs 60 字符/10 词）。
- 按 brief 规则：顺位找第一个差异，准则 2 的差异小于准则 4 的差异，且准则 5 也站 #8 一边；#8 的角度正是任务原文列在首位的 deadpan understatement。#8 胜。

## 冠军行

> small refactor: 214 files, 3 lines of actual change

- 字符数（脚本实测）：51 字符，门内（1–140）。
- 词数（脚本实测）：9 词。字节数：51。
- 逐条覆盖核查：准则 1——单行 commit message，AI agent 口吻，同时含 "small refactor" 与 214 ✓；准则 2——"3 lines of actual change" 单读落点，冷面审计式笑点 ✓；准则 3——214 文件 vs 3 行实际改动，落差即整行 ✓；准则 4——教科书级 "small refactor: …" subject 句式，全程在口吻内，无 meta、无解释 ✓；准则 5——51 字符/9 词，每词有位置 ✓。
- 亚军：#16 "refactor: 214 files, one typo fixed, 213 files of collateral"（60 字符）。
- 季军：#5 "small refactor: renamed a thing, 214 files disagreed"（52 字符）。

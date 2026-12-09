# 全量标注

可读全文 165 篇，其中 165 篇的模型维度已经齐。扁平表在 `data/annotations_llm.csv`，每篇一份在 `annotations/full/`。
累计费用 2.69 美元。

达到一致阈值、可以进入模板的维度：abstract_moves、abstract_numbers、claim_strength、contribution_audience、contributions、design_implications、discussion_moves、game_cases、game_terms、intro_claims、intro_moves、limitations_impact、named_framework、rq_form、title_form。
未验证、只留着不写进模板规则的维度：related_organization、related_gap、closest_work、method_report、results_report、game_intro。
`named_framework` 的示意图、`limitations_impact` 的影响和应对这两项没过阈值，这两个维度先整体保留。
盲标表仍在 `review/blind/`。那 8 个字段有了人工判断之后再决定去留。

没有全文、所以没标的入选论文：130 篇。
全文不可用、所以没标的：

- W4390496021：下载到的不是正文
- W4410236259：下载到的不是正文
- W7130730656：下载到的不是正文

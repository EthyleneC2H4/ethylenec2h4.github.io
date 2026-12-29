# Yixi Wang · C2H4

[**ethylenec2h4.github.io**](https://ethylenec2h4.github.io/) · [Education](https://ethylenec2h4.github.io/#education) · [Projects](https://ethylenec2h4.github.io/#projects) · [Open source](https://ethylenec2h4.github.io/#open-source)

My personal homepage. It brings together my work on coding agents, evaluation, graph learning and formal proofs. The page uses static HTML, CSS and local images.

## Local preview

Run this command from the repository root and open [localhost:8000](http://127.0.0.1:8000/).

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

## Where to edit

| Change | File |
| --- | --- |
| Introduction, education, project order, contributions and search metadata | [index.html](index.html) |
| Layout, typography, breakpoints and print styles | [assets/css/style.css](assets/css/style.css) |
| Avatar and project illustrations | [assets/images](assets/images/) |
| Site mark and university icons | [assets/icons](assets/icons/) |
| Missing-page message | [404.html](404.html) |

Keep the project anchors stable so direct links still work. When changing a result, update both the SVG and the image description. GitHub Pages publishes the root of `main`. The empty [.nojekyll](.nojekyll) file keeps the site static.

## Figure sources

- [AgentLens](https://github.com/EthyleneC2H4/agent-lens/pull/1#issuecomment-5421281745) — passing trials for each of the five tasks, grouped by outcome.
- [CodeYX](https://github.com/EthyleneC2H4/CodeYX#plan-a-change) — an illustrated planning session.
- [HeteroDriverGNN](https://github.com/EthyleneC2H4/HeteroDriverGNN) — a schematic of overlapping interaction networks.
- [OpenGoat](https://github.com/EthyleneC2H4/opengoat-proofs#start-with-one-proof) — an auxiliary inequality in the circuit-counting proof.
- [BlueCode](https://github.com/EthyleneC2H4/Bluecode/blob/main/packages/eval/retention-results/confirmed-query-only-1.json) — cumulative input tokens in an offline replay.
- [Transformers from Scratch](https://github.com/EthyleneC2H4/transformer-from-scratch-zh/tree/main/chapters/ch03_mini_gpt) — five recorded training and validation losses.

The layout draws inspiration from [Jon Barron’s homepage](https://jonbarron.info/). The avatar comes from [my GitHub profile](https://github.com/EthyleneC2H4). The university icons come from [NUS](https://www.comp.nus.edu.sg/wp-content/uploads/2023/09/cropped-favicon-192x192.png) and [Nanjing University](https://www.nju.edu.cn/en/images/favicon.png).

## 中文维护说明

在 `index.html` 里直接修改简介、学历、项目和贡献。项目缩略图放在 `assets/images/`，修改实验数字时请同步更新图片和替代文本。用上面的命令在本地预览，确认手机和桌面排版后推送到 `main` 即可发布。

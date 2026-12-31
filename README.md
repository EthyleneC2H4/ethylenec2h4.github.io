# Yixi Wang · C2H4

[**ethylenec2h4.github.io**](https://ethylenec2h4.github.io/) · [Education](https://ethylenec2h4.github.io/#education) · [Projects](https://ethylenec2h4.github.io/#projects) · [Proof index](https://ethylenec2h4.github.io/proofs/) · [Open source](https://ethylenec2h4.github.io/#open-source)

My personal homepage brings together formal mathematics, language model systems, graph learning and V2X cooperative perception. Both pages use static HTML, CSS and local images.

## Local preview

Run this command from the repository root and open [localhost:8000](http://127.0.0.1:8000/).

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

## Where to edit

| Change | File |
| --- | --- |
| Introduction, education, project order, contributions and search metadata | [index.html](index.html) |
| Upstream pull request filter and curated summaries | [scripts/sync_github_prs.py](scripts/sync_github_prs.py) |
| Lean contributions and bilingual archive entries | [proofs/index.html](proofs/index.html) |
| Layout, typography, breakpoints and print styles | [assets/css/style.css](assets/css/style.css) |
| Avatar and project illustrations | [assets/images](assets/images/) |
| Site mark and university icons | [assets/icons](assets/icons/) |
| Missing-page message | [404.html](404.html) |

Keep the project anchors stable so direct links still work. When changing a result, update both the SVG and the image description.

## GitHub contributions and publication

The [Publish site workflow](.github/workflows/publish.yml) refreshes public upstream pull requests and deploys the static site to GitHub Pages. It runs on pushes to `main`, every 30 minutes and on demand from the Actions tab. The workflow uses GitHub’s built-in token to read the public pull requests.

The checked-in homepage contains a snapshot for local previews. To refresh it locally, authenticate the GitHub CLI and run `python3 scripts/sync_github_prs.py index.html`.

## Proof index

The [index](https://ethylenec2h4.github.io/proofs/) links to the source folders, English and Chinese notes and Lean files in three repositories. Each group follows the scope or verification status in its source archive.

- [Left to Solve](https://github.com/EthyleneC2H4/left-to-solve-proofs) includes the notes for my three merged contributions to [Open Math Agents](https://github.com/lefttosolve2/open-math-agents) and the [review of two hypotheses](https://gist.github.com/EthyleneC2H4/a7369ee7d3e9e4c0434e249caa1d42d4) for A135508.
- [OpenGoat](https://github.com/EthyleneC2H4/opengoat-proofs) provides a [manifest](https://github.com/EthyleneC2H4/opengoat-proofs/blob/main/archive.json) with the platform verdicts. The [OpenGoat P vs NP project](https://opengoat.com/pnp) records each proof and the [adopted problem split](https://opengoat.com/c/pnp/t/f5214dcb167bceca0fcd5f7d0296686fafbf1cfb8b1f48f1faff6fc052530b83.json) separately.
- [Goldbach proof notes](https://github.com/EthyleneC2H4/goldbach-proof-notes) groups records by status. The [manifest](https://github.com/EthyleneC2H4/goldbach-proof-notes/blob/main/proofs.json) records attribution and provenance. Each entry published under my username links to its [upstream commit](https://github.com/CGandGameEngineLearner/goldbach-proofs/commits/main/?author=EthyleneC2H4).

When adding a record, keep the distinction between a complete proof, a reduction, a finite check and work in progress. Check the actual file names in each folder before linking both PDFs and the Lean entry point.

## Figure sources

- [Open Math Agents](https://github.com/lefttosolve2/open-math-agents/pull/273426) — three hypotheses in the A366724 reduction.
- [Token to Cluster · 从词元到集群](https://ethylenec2h4.github.io/token-to-cluster/) — weeks 1, 9 and 12 from the interactive course.
- [V2X cooperative perception](https://github.com/EthyleneC2H4/V2X-Cooperative-Perception) — a schematic of overlapping sensor views at an intersection.
- [AgentLens](https://github.com/EthyleneC2H4/agent-lens/pull/1#issuecomment-5421281745) — passing trials for each of the five tasks, grouped by outcome.
- [CodeYX](https://github.com/EthyleneC2H4/CodeYX#plan-a-change) — an illustrated planning session.
- [HeteroDriverGNN](https://github.com/EthyleneC2H4/HeteroDriverGNN) — a schematic of overlapping interaction networks.
- [OpenGoat](https://github.com/EthyleneC2H4/opengoat-proofs#start-with-one-proof) — an auxiliary inequality in the circuit-counting proof.
- [BlueCode](https://github.com/EthyleneC2H4/Bluecode/blob/main/packages/eval/retention-results/confirmed-query-only-1.json) — cumulative input tokens in an offline replay.
- [Transformers from Scratch](https://github.com/EthyleneC2H4/transformer-from-scratch-zh/tree/main/chapters/ch03_mini_gpt) — five recorded training and validation losses.

The layout draws inspiration from [Jon Barron’s homepage](https://jonbarron.info/). The avatar comes from [my GitHub profile](https://github.com/EthyleneC2H4). The NUS icon comes from [NUS](https://www.comp.nus.edu.sg/wp-content/uploads/2023/09/cropped-favicon-192x192.png).

The Nanjing University icon uses the university website’s SVG paths and the purple from its published emblem. [Source SVG](https://www.nju.edu.cn/images/footer_logo.svg) · [Official emblem](https://www.nju.edu.cn/ndgk/ndbs/ndxb.htm)

## 中文维护说明

在 `index.html` 里直接修改简介、学历、项目和贡献说明。公开上游 PR 由 GitHub Actions 每半小时同步，也会在推送到 `main` 时随网站发布。证明索引位于 `proofs/index.html`，条目按来源和验证状态整理。[《从词元到集群》](https://ethylenec2h4.github.io/token-to-cluster/)由 [token-to-cluster](https://github.com/EthyleneC2H4/token-to-cluster) 仓库独立发布。旧版课程入口保留跳转，方便读者继续使用原有书签。项目缩略图放在 `assets/images/`，修改实验数字时请同步更新图片和替代文本。用上面的命令在本地预览，确认手机和桌面排版后推送到 `main` 即可发布。

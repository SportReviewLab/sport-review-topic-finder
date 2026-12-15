# 体育综述选刊与选题 · Sport review journal & topic finder

中英对照的开源网页工具：帮你从"哪个方向热"一路走到"写什么题目、投哪本期刊"。所有文献和方向都限定在与体育相关（哪怕只有一点相关）的范围内。

A bilingual (Chinese/English) open-source web tool that takes you from "which area is hot" to "which title to write and which journal to target". Every paper and topic is limited to sport-related literature.

---

## 有什么 · What's inside

| 页面 Tab | 作用 Purpose |
|---|---|
| 总览 Overview | 126,761 篇体育相关综述的热点地图 · topic map of 126,761 sport-related reviews |
| 文献启示 Literature guidance | 对照两篇文献计量论文（Ling & Yin 2026；Zwack 等 2025），逐条在 PubMed 查新，给出可以直接动笔的题目、需要换角度的题目和已被写满的方向 · two bibliometric papers checked claim by claim in PubMed: topics to start now, topics needing a new angle, saturated directions |
| 最新动态 Latest | 快照之后 PubMed 新收录的体育相关综述（每天更新）· sport-related reviews indexed since the snapshot (updated daily) |
| 热点方向 Hot topics | 57 个细分方向的体量、增速与趋势 · volume, growth and trend of 57 topics |
| 选题工作台 Topic workbench | 组合概念 → 实时查 PubMed → 判断可写性、新颖性、可发性，给出题目和期刊 · combine concepts, query PubMed live, judge writability, novelty and publishability, get titles and journals |
| 期刊库 / 选刊助手 Journals / Journal finder | 2,396 本中科院 1–3 区 SCIE/SSCI 期刊的分区、影响因子、体育综述发文量与实测审稿周期 · 2,396 SCIE/SSCI journals in CAS zones 1–3 with metrics, sport-review output and measured review times |

## 三种用法 · Three ways to use it

1. **在线打开（推荐）· Open online**：部署后任何人打开网址即可使用，网页会直接连接 PubMed（NCBI E-utilities）获取最新数据，不需要登录、不需要 Claude。 After deployment anyone can open the URL; the page talks to PubMed (NCBI E-utilities) directly. No login, no Claude needed.
2. **本地打开 · Locally**：在这个文件夹里运行 `python3 -m http.server 8000`，然后打开 `http://localhost:8000`。（直接双击 index.html 不行，浏览器会拦截读取 data/ 文件。） Run `python3 -m http.server 8000` in this folder and open `http://localhost:8000` (double-clicking index.html does not work because browsers block reading data/).
3. **在 claude.ai 里打开 · On claude.ai**：原作者的 claude.ai 页面使用你自己的 PubMed 连接器和数据库；未登录的访客看到的是快照数据。 The author's claude.ai page uses the viewer's own PubMed connector; signed-out visitors see the snapshot.

## 部署到 GitHub Pages（每天自动更新）· Deploy on GitHub Pages (auto-updates daily)

1. 登录 GitHub，右上角 **+ → New repository**：仓库名填 `sport-review-topic-finder`，选 **Public**，不要勾选 "Add a README"，点 **Create repository**。 Create a **public** repository named `sport-review-topic-finder`, without a README.
2. 在新仓库页面点 **uploading an existing file**，把解压后文件夹里的**所有内容**拖进去（包括 `.github` 文件夹），点 **Commit changes**。macOS 的访达默认隐藏 `.github`：先按 **Cmd+Shift+.** 显示隐藏文件，再全选拖入。 Click "uploading an existing file", drag in **everything inside** the unzipped folder (including `.github`; on macOS press Cmd+Shift+. in Finder to show it), then Commit changes.
3. 检查仓库里有没有 `.github/workflows/deploy.yml`。没有的话：**Add file → Create new file**，文件名填 `.github/workflows/deploy.yml`，把本包里同名文件的内容粘贴进去，Commit。 If `.github/workflows/deploy.yml` is missing, create it with Add file → Create new file and paste the contents.
4. **Settings → Pages → Build and deployment → Source** 选 **GitHub Actions**。 Set Settings → Pages → Source to **GitHub Actions**.
5. 打开 **Actions** 标签 → 左侧 **Update data and deploy site** → **Run workflow**。1–2 分钟后运行结果里会显示网址：`https://<你的用户名>.github.io/sport-review-topic-finder/`。第 2 步上传时自动触发的那次运行如果显示失败（当时还没开 Pages），不用管。 Open Actions → "Update data and deploy site" → Run workflow. The run shows the site URL after 1–2 minutes. Ignore a failed run from step 2 (Pages was not enabled yet).
6. 之后每天北京时间 21:40 自动从 PubMed 抓取新综述、更新 `data/live.json` 并重新发布，不用再管。（可选）在 NCBI 申请免费 API key，放到 Settings → Secrets and variables → Actions → New repository secret，名称 `NCBI_API_KEY`。 It then refreshes PubMed data and redeploys every day at 21:40 Beijing time. Optional: add a free NCBI API key as the secret `NCBI_API_KEY`.

说明：GitHub 规定工作流用自带令牌推送的提交不会触发"从分支发布"的重新构建，所以本包用 GitHub Actions 直接发布（第 4 步），每天的数据更新才会真正出现在网站上。如果仓库长期没有任何提交，GitHub 可能会暂停定时任务，到 Actions 页面重新启用即可。

Note: commits pushed by a workflow's own token do not trigger branch-based Pages builds, so this package deploys through GitHub Actions (step 4); that is what makes the daily data refresh show up on the site. If GitHub ever pauses the schedule, re-enable it on the Actions page.

其他静态托管（Netlify、Cloudflare Pages、Vercel）也可以：不需要构建命令，发布目录就是本文件夹。没有每日任务时，网页会在访客打开时直接从 PubMed 补齐快照之后的数据。中国大陆访问 GitHub Pages 可能较慢；如需国内稳定访问，可用阿里云 OSS、腾讯云 COS 等的静态网站托管（绑定自定义域名需要备案）。

Other static hosts (Netlify, Cloudflare Pages, Vercel) work too: no build command, publish this folder. Without the daily job, the page fills in new records from PubMed when a visitor opens it. GitHub Pages can be slow from mainland China; static hosting on Alibaba Cloud OSS or Tencent COS is an option (a custom domain there needs ICP filing).

## 文件结构 · Files

```
index.html                     页面（由 src/ 组装）· the page (assembled from src/)
data/journals.json             期刊数据 · journal data
data/topics.json               57 个方向的趋势与分类规则 · topic trends and classification rules
data/workbench.json            选题工作台词典与 AI 案例 · workbench dictionary and AI case study
data/lit.json                  文献启示（两篇论文 × PubMed 查新）· literature guidance
data/live.json                 快照后新增综述（每日任务更新）· reviews added since the snapshot (daily job)
.github/workflows/deploy.yml   每日更新数据并发布网站 · daily data refresh and deployment
scripts/update_live.mjs        每日更新脚本（Node 18+，无依赖）· daily updater (Node 18+, no dependencies)
scripts/core.cjs               页面与脚本共用的分类/过滤规则 · classification and sport filter shared by page and script
src/                           页面源码 · page source (head.html, body.html, core.js, app.js)
tools/                         重新生成 index.html 与文献启示数据的脚本 · scripts to rebuild index.html and lit.json
```

修改页面后运行 `python3 tools/assemble.py` 重新生成 `index.html` 和 `scripts/core.cjs`。重新查新"文献启示"：`cd tools && python3 lit_fetch.py && python3 lit_picks.py && python3 lit_data.py`（需要联网访问 PubMed，约 5 分钟）。

After editing the source, run `python3 tools/assemble.py`. To refresh the literature guidance: `cd tools && python3 lit_fetch.py && python3 lit_picks.py && python3 lit_data.py` (needs network access to PubMed, about 5 minutes).

## 数据口径与局限 · Data and limits

- 数字均为 PubMed 检索命中数，未经人工筛选；"推荐/需换角度/不建议"是作者逐篇看过已有综述标题后的判断。动笔前请做完整预检索，并查 PROSPERO、OSF、INPLASY。 Numbers are unscreened PubMed hits; verdicts are judgements after reading existing review titles. Run a full pre-search and check PROSPERO, OSF and INPLASY before writing.
- 期刊分区与影响因子随年度更新，投稿前请以官方来源为准。 Journal metrics change every year; verify with official sources before submitting.
- 数据来源、版权与免责声明见 [NOTICE.md](NOTICE.md)。 See NOTICE.md for sources, rights and disclaimers.

## 许可 · License

代码采用 MIT 许可（见 [LICENSE](LICENSE)）。数据和第三方内容不在 MIT 许可范围内，见 [NOTICE.md](NOTICE.md)。

Code is MIT-licensed (see LICENSE). Data and third-party content are not covered by the MIT license; see NOTICE.md.

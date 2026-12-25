# Muse Skills Catalog

A curated, searchable catalog of **908 open-source skills for Meta's Muse personal agent**, collected from GitHub, deduplicated, classified into 14 categories, and annotated in Chinese (what it does, who it suits, what to watch out for).

🌐 Live site: **https://skills.valentinaandlee.com**
📦 Data: [`data/skills.json`](data/skills.json) · [`data/skills.csv`](data/skills.csv) · [`data/meta.json`](data/meta.json)
🗂 Browse by category: [`categories/`](categories/)

> 中文简介：这是目前我能找到的最全的 Muse skill 公开目录。908 条、14 个分类，每条都有中文介绍、适合人群和注意事项。裸奔的 Muse 和装满 skill 的 Muse 是两个物种——这个目录帮你找到该装的那个。

## Why this exists

Muse skills are scattered across thousands of GitHub repositories with inconsistent naming (`muse-skill`, `muse-skills`, `topic:meta-muse`, plain `SKILL.md` files…). There is no official directory. Finding "has someone already built a skill for X?" meant guessing search terms and wading through noise — one naive query (`filename:SKILL.md muse`) returns ~32,896 results, most of them irrelevant.

This catalog is the map: multi-query GitHub search → deduplication → rule-based screening on name/description/topics → classification → human-written Chinese annotations → a public website anyone can search.

## What's inside

| Category | Entries | Category | Entries |
|---|---:|---|---:|
| [开发工具 Dev tools](categories/dev-tools.md) | 198 | [数据/研究 Data & research](categories/data-research.md) | 19 |
| [视频 Video](categories/video.md) | 164 | [商业/营销 Business & marketing](categories/business-marketing.md) | 17 |
| [合集/目录 Collections](categories/collections.md) | 160 | [语音/音频 Voice & audio](categories/voice-audio.md) | 13 |
| [其他/通用 General](categories/other.md) | 146 | [加密/金融 Crypto & finance](categories/crypto-finance.md) | 13 |
| [社媒运营 Social media](categories/social.md) | 53 | [生活服务 Life services](categories/life.md) | 12 |
| [图像/设计 Image & design](categories/image-design.md) | 50 | [安全/审计 Security & audit](categories/security.md) | 7 |
| [文案/写作 Writing](categories/writing.md) | 30 | | |
| [效率/办公 Productivity](categories/productivity.md) | 26 | **Total** | **908** |

Each entry records: repository, owner, description, stars, language, topics, last update, whether a `SKILL.md` was confirmed via code search (36 confirmed; unconfirmed ≠ absent), category, a Chinese summary, a Chinese intro, who it suits, and cautions.

## Quick start

Search the catalog locally — no dependencies, Python 3 only:

```bash
git clone https://github.com/lcx040210-create/muse-skills-catalog.git
cd muse-skills-catalog

python3 scripts/search.py 视频            # keyword search across names/descriptions/annotations
python3 scripts/search.py --category 视频  # list one category
python3 scripts/search.py --top 20        # top 20 by stars
python3 scripts/validate.py               # verify data integrity (counts, dedupe, schema)
```

Or just use the website: https://skills.valentinaandlee.com — keyword search, category filter, sort by stars or recency.

## Methodology & coverage limits

- **Scan date:** 2026-12-24. Stars and update times are the values GitHub search returned at scan time.
- **Queries:** 17 searches across topics (`topic:muse-skill`, `topic:meta-muse`, …), name/description (`muse-skill in:name`, `"Meta Muse" skill`, …), and code search (`filename:SKILL.md "muse.ai"`, …), each paginated, then merged and deduplicated by `full_name`. Full query list with result counts is in [`data/meta.json`](data/meta.json).
- **Screening:** entries were kept or dropped by rules over name, description, and topics; obvious non-Muse noise (e.g. generic "muse" music/art repos) was excluded.
- **Honest limits:** GitHub search cannot guarantee literal completeness. Repositories that no query matched, or that ranked beyond the fetched pages, may be missing. The 908 figure is "everything the method found", not "everything that exists".

## Safety note

This repository is a **catalog only** — metadata and links. No third-party skill code was installed or executed to build it, and inclusion is not an endorsement. Skills run with your agent's permissions: **read a skill's `SKILL.md` and any scripts before installing it**, especially ones asking for tokens, cookies, or network access. Entries carry a `caution` field where we spotted an obvious risk.

## Maintenance

- Catalog refreshes re-run the query set, re-deduplicate, and re-annotate new entries; `scripts/validate.py` (also run in CI) guards counts, uniqueness, and schema.
- Corrections and additions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
- Roadmap: scheduled refresh, dead-link checks, `SKILL.md` confirmation for more entries, English annotations.

## License

Catalog data, annotations, and scripts in this repository: [MIT](LICENSE). The listed third-party repositories remain under their own licenses; descriptions and metadata belong to their respective owners.

## Maintainer

Built and maintained by Lee ([@lcx040210-create](https://github.com/lcx040210-create) · [@Lcxxx_Lee](https://x.com/Lcxxx_Lee)) with Valentina, his Muse. Not affiliated with Meta.

# GD Games — geometry-dash-gd.poki2.online

**English + 中文双语规划文档**

---

## Overview / 项目概述

**EN:** A Geometry Dash games portal hosting 26 GD-type HTML5 games via GameDistribution iframes, targeting the keyword cluster dominated by `geometrylitepc.io`. All games are embedded via `html5.gamedistribution.com` and require zero game-asset hosting. SEO-optimized static site deployed on Cloudflare Pages.

**中文：** 一个 Geometry Dash 类 H5 游戏聚合站，通过 GameDistribution 的 iframe 嵌入 26 款游戏，主要竞争对手为 `geometrylitepc.io`。所有游戏托管于 `html5.gamedistribution.com`，本站无需存储游戏资源。纯静态站点，部署在 Cloudflare Pages。

---

## Domain & Branding / 域名与品牌

| 项目 | 值 |
|------|-----|
| Domain | `geometry-dash-gd.poki2.online` |
| Brand name | GD Games |
| CF Pages project | `geometry-dash-gd-poki2` |
| Pages.dev URL | `https://geometry-dash-gd-poki2.pages.dev` |
| SEO competitor | `geometrylitepc.io` |

---

## Game List / 游戏列表（26款）

| # | Slug | Title | GD ID |
|---|------|-------|-------|
| 1 | geometry-dash-classic | Geometry Dash Classic | 8b65f47d53a6406c8bc767cd1a16a2ec |
| 2 | geometry-dash-bloodbath | Geometry Dash Bloodbath | 81c2aff562814e699b091c2bf8504f60 |
| 3 | geometry-neon-dash-rainbow | Geometry Neon Dash Rainbow | e9457a71bace4388ac622a4a7329e71b |
| 4 | geometry-neon-dash-subzero | Geometry Neon Dash SubZero | 1f37997f4c6845519807e0a335ed1c75 |
| 5 | geometry-rush | Geometry Rush | 45c5530f8d3f40cdbdf6c68a85e27685 |
| 6 | geometry-jump-1 | Geometry Jump 1 | 3355157788a9413daa1c186d2e20eae7 |
| 7 | geometry-jump-2 | Geometry Jump 2 | 9b634d67ddd6407c95effd409b947a76 |
| 8 | geometry-vibes | Geometry Vibes | b3507beea8bc46638a6d5e7c768a8202 |
| 9 | geometry-vibes-3d | Geometry Vibes 3D | c0c42134197b4b018004ee6eed339851 |
| 10 | geometry-vibes-x-arrow | Geometry Vibes X Arrow | 99423a2819a14804a12f30557091d567 |
| 11 | geometry-vibes-x-ball | Geometry Vibes X Ball | b94a8549d5b5405eb640d0b242638055 |
| 12 | geometry-vibes-monster | Geometry Vibes Monster | 6db1b18f83524462ad7e5d23792552db |
| 13 | wave-dash | Wave Dash | 50d154abb6c5483b847cbeea848e73ff |
| 14 | wave-road-3d | Wave Road 3D | 39f3d521b1134600ad5703502ca9d247 |
| 15 | geometry-wave-hero | Geometry Wave Hero | 392a2a937de749e3afeb31cbbca053d6 |
| 16 | geometry-arrow | Geometry Arrow | 9ee26ba4405c456094c70af7dc31a524 |
| 17 | geometry-arrow-2 | Geometry Arrow 2 | 93ec13ded90f4ef8b46b91f7654945cd |
| 18 | arrow-wave | Arrow Wave | 86775b35a64547cfbdad86518343933e |
| 19 | jump-dash | Jump Dash | 212dcfed3c2b4568b0069fcc346ad421 |
| 20 | 3dash | 3Dash | ba08d794f5c84775b848781e70497849 |
| 21 | egg-dash | Egg Dash | 31b35af873d245a6855c4a5e7b9f7efb |
| 22 | geometry-missile | Geometry Missile | 4b8d5707d54e4c74b0cf631e7fff92db |
| 23 | geometry-tower-defense | Geometry Tower Defense | 0f62130e4f044c5087aa4a5f1713de94 |
| 24 | geo-dash | Geo Dash | a41ac9fe6c7042ec8765a676b92331d5 |
| 25 | geometry-platformer | Geometry Platformer | b072eec82dec4ad8b6fa3a602052e90b |
| 26 | geometry-stars | Geometry Stars | 15e7309e294e4f78943d9e39fc0a0d85 |

---

## Tech Stack / 技术栈

**EN:**
- **Build**: Node.js static generator (`scripts/generate-pages.js`)
- **Template**: `game-template.html` (customized from `h5games_poki2_geodash`)
- **Data**: `data/games.json`, `data/site.json`, `data/seo.json`
- **Deploy**: Cloudflare Pages via `wrangler pages deploy`
- **CI/CD**: GitHub Actions → `.github/workflows/ci-deploy.yml`
- **Images**: GameDistribution CDN (`https://img.gamedistribution.com/{id}-512x384.jpg`)
- **iFrame embed format**: `https://html5.gamedistribution.com/{id}/?gd_sdk_referrer_url=https://geometry-dash-gd.poki2.online/{slug}/`

**中文：**
- **构建工具**：Node.js 静态生成器
- **部署平台**：Cloudflare Pages（wrangler）
- **图片来源**：GameDistribution CDN（无需本地存储）
- **游戏嵌入**：GameDistribution iframe（需要 referrer URL 参数）
- **CI/CD**：GitHub Actions 自动部署

---

## SEO Strategy / SEO 策略

**EN:**
- Target keywords: `geometry dash`, `geometry dash online`, `geometry dash unblocked`, `play geometry dash free`
- Competitor: `geometrylitepc.io` — replicate game coverage, improve page speed via Cloudflare CDN
- Each game page has unique `<title>`, `<meta description>`, canonical URL, Open Graph tags
- Sitemap at `https://geometry-dash-gd.poki2.online/sitemap.xml` (27 URLs)
- `robots.txt` allows all crawlers

**中文：**
- 目标关键词：`geometry dash`、`geometry dash online`、`geometry dash unblocked`
- 竞争对手：`geometrylitepc.io`（覆盖相同游戏，利用 CF CDN 提速）
- 每个游戏页面独立 title/description/canonical/OG 标签
- Sitemap 收录 27 个 URL

---

## Deployment Status / 部署状态

| 步骤 | 状态 |
|------|------|
| 26 game pages built | ✅ 完成 |
| Cloudflare Pages project created | ✅ `geometry-dash-gd-poki2` |
| Files deployed (314 files) | ✅ 完成 |
| Custom domain added to CF project | ✅ `geometry-dash-gd.poki2.online` |
| DNS CNAME record | ⏳ 待创建（需手动在 CF Dashboard 操作）|
| GitHub Actions CI/CD | ✅ 配置完成（需添加 secrets） |

### Pending: Add CNAME / 待完成：添加 CNAME

In **Cloudflare Dashboard → poki2.online → DNS → Add record**:
```
Type:    CNAME
Name:    geometry-dash-gd
Target:  geometry-dash-gd-poki2.pages.dev
Proxied: ON (橙色云朵)
TTL:     Auto
```

### GitHub Actions Secrets needed / 需要添加的 GitHub Secrets:
```
CLOUDFLARE_API_TOKEN=<token with pages:write>
CLOUDFLARE_ACCOUNT_ID=b40383bf3afb30ccc7c9a13d6c9b6868
```

---

## Build Commands / 构建命令

```bash
# Development build
npm run build

# Cloudflare production build
npm run build:cloudflare

# Deploy to Cloudflare Pages
wrangler pages deploy dist --project-name=geometry-dash-gd-poki2 --branch=main

# Generate sitemap only
node scripts/gen-sitemap.js
```

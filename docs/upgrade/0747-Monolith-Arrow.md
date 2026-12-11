---
title: "部落冲突 coc 擎天箭矢升级数据"
navTitle: "擎天箭矢"
shownTitle: "擎天箭矢"
englishName: "Monolith Arrow"
description: "擎天箭矢使弓箭女皇的攻击按目标的最大生命值造成额外伤害。"
module: upgrade-home
imgFolder: home_heroes/0747
wiki: https://clashofclans.fandom.com/wiki/Monolith_Arrow
canonical: /upgrade/0747-Monolith-Arrow
dataSyncedOn: 2026-10-13
---

<script setup>
const tableExtraInfo0 = [
    {
        "column": 6,
        "type": "cost",
        "icon": "Shiny_Ore",
        "gpClass": "research",
        "noGoldPass": true
    },
    {
        "column": 7,
        "type": "cost",
        "icon": "Glowy_Ore",
        "gpClass": "research",
        "noGoldPass": true
    },
    {
        "column": 8,
        "type": "cost",
        "icon": "Starry_Ore",
        "gpClass": "research",
        "noGoldPass": true
    }
];
</script>

<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Monolith_Arrow.png" :imgAlt="$frontmatter.navTitle" :isSmallImg="true" />

<SmallTitle>重要说明</SmallTitle>

1. [弓箭女皇](/upgrade/0201-Archer-Queen)的攻击会按目标的最大生命值造成额外伤害。擎天箭矢每升3级，各人口档位的额外伤害比例提升0.1%至0.5%；从9级开始，每次还提高1%的伤害减免。
2. 部署人口超过 250 后使用第三档伤害比例；超过 460 人口也不会使装备失效。<small>（来源：<a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-anime-fury-update-is-here/" target="_blank" rel="noopener noreferrer">Supercell 六月更新公告</a>、<a href="https://clashofclans.fandom.com/wiki/Monolith_Arrow#History" target="_blank" rel="noopener noreferrer">部落冲突维基更新历史</a>）</small>
3. 计算部署人口时，[图腾法术](/upgrade/0109-Totem-Spell) 的图腾计作 1 人口。<small>（来源：<a href="https://supercell.com/en/games/clashofclans/blog/release-notes/august-update-3/" target="_blank" rel="noopener noreferrer">Supercell 八月更新公告</a>）</small>

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="所属英雄" pValue="弓箭女皇" />
    <UnitProperty pKey="技能类型" pValue="被动技能" />
    <UnitProperty pKey="装备稀有度" pValue="史诗" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<UnitTable :tableExtraInfo="tableExtraInfo0">

| 等级 | 额外伤害<br>（180 人口以下） | 额外伤害<br>（181–250 人口） | 额外伤害<br>（251 人口以上） | 技能期间<br>伤害减少 | 生命值增加 | 升级费用 | 升级费用 | 升级费用 | 所需<br>铁匠铺等级 | 所需<br>大本等级 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 9.5% | 7% | 4% | 3% | 100 | \ | \ | \ | 1 | 8 |
| 2 | 9.5% | 7% | 4% | 3% | 140 | 120 | \ | \ | 1 | 8 |
| 3 | 10% | 7.5% | 4.1% | 3% | 180 | 240 | 20 | \ | 1 | 8 |
| 4 | 10% | 7.5% | 4.1% | 3% | 220 | 400 | \ | \ | 1 | 8 |
| 5 | 10% | 7.5% | 4.1% | 3% | 260 | 600 | \ | \ | 1 | 8 |
| 6 | 10.5% | 8% | 4.2% | 3% | 300 | 840 | 100 | \ | 1 | 8 |
| 7 | 10.5% | 8% | 4.2% | 3% | 340 | 1120 | \ | \ | 1 | 8 |
| 8 | 10.5% | 8% | 4.2% | 3% | 380 | 1440 | \ | \ | 1 | 8 |
| 9 | 11% | 8.5% | 4.3% | 4% | 420 | 1800 | 200 | 10 | 1 | 8 |
| 10 | 11% | 8.5% | 4.3% | 4% | 460 | 1900 | \ | \ | 1 | 8 |
| 11 | 11% | 8.5% | 4.3% | 4% | 500 | 2000 | \ | \ | 1 | 8 |
| 12 | 11.5% | 9% | 4.4% | 5% | 540 | 2100 | 400 | 20 | 1 | 8 |
| 13 | 11.5% | 9% | 4.4% | 5% | 580 | 2200 | \ | \ | 3 | 10 |
| 14 | 11.5% | 9% | 4.4% | 5% | 620 | 2300 | \ | \ | 3 | 10 |
| 15 | 12% | 9.2% | 4.5% | 6% | 680 | 2400 | 600 | 30 | 3 | 10 |
| 16 | 12% | 9.2% | 4.5% | 6% | 700 | 2500 | \ | \ | 5 | 12 |
| 17 | 12% | 9.2% | 4.5% | 6% | 740 | 2600 | \ | \ | 5 | 12 |
| 18 | 12.5% | 9.4% | 4.6% | 7% | 780 | 2700 | 600 | 50 | 5 | 12 |
| 19 | 12.5% | 9.4% | 4.6% | 7% | 820 | 2800 | \ | \ | 7 | 14 |
| 20 | 12.5% | 9.4% | 4.6% | 7% | 860 | 2900 | \ | \ | 7 | 14 |
| 21 | 13% | 9.6% | 4.7% | 8% | 900 | 3000 | 600 | 100 | 7 | 14 |
| 22 | 13% | 9.6% | 4.7% | 8% | 940 | 3100 | \ | \ | 8 | 15 |
| 23 | 13% | 9.6% | 4.7% | 8% | 980 | 3200 | \ | \ | 8 | 15 |
| 24 | 13.5% | 9.8% | 4.8% | 9% | 1020 | 3300 | 600 | 120 | 8 | 15 |
| 25 | 13.5% | 9.8% | 4.8% | 9% | 1080 | 3400 | \ | \ | 9 | 16 |
| 26 | 13.5% | 9.8% | 4.8% | 9% | 1120 | 3500 | \ | \ | 9 | 16 |
| 27 | 14% | 10% | 5% | 10% | 1160 | 3600 | 600 | 150 | 9 | 16 |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/08/31">
        <TimelineRow>图腾法术召唤物的人口计数由错误的 20 修正为 1，修复过快消耗擎天箭矢部署人口额度的问题。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/august-update-3/" target="_blank" rel="noopener noreferrer">官方公告</a>（08/30 发布；<a href="https://clashofclans.fandom.com/wiki/Diggy?oldid=625147#History" target="_blank" rel="noopener noreferrer">更新日期</a>）</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/06/16">
        <TimelineRow>移除部署人口超过460后擎天箭矢失效的限制。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/06/04">
        <TimelineRow>擎天箭矢在狂怒动漫奖章活动中开放。</TimelineRow>
    </TimelineItem>
</Timeline>


<p><small>数值核对：2026-10-13 · <a href="https://clashofclans.fandom.com/wiki/Monolith_Arrow?oldid=625282" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

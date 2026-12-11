---
title: "部落冲突 暴雪战斧装备升级数据"
navTitle: "暴雪战斧"
shownTitle: "暴雪战斧"
englishName: "Blizzard Axe"
description: "野蛮人之王的首件传奇装备。查询满级矿石用量、铁匠铺要求和各等级的技能数值。"
module: upgrade-home
imgFolder: home_heroes/0708
wiki: https://clashofclans.fandom.com/wiki/Blizzard_Axe
canonical: /upgrade/0708-Blizzard-Axe
dataSyncedOn: 2026-12-11
---

<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Blizzard_Axe.png" :imgAlt="$frontmatter.navTitle" :isSmallImg="true" />

<SmallTitle>说明</SmallTitle>

1. 暴雪战斧是[野蛮人之王](/upgrade/0200-Barbarian-King)的首件传奇装备。达到 8 本后，可通过铸造活动免费获取。
2. 暴雪会对范围内的敌方部队和建筑造成伤害并减速，还会将敌方部队拉向中心。越靠近中心，伤害和减速效果越强。
3. 蛮王同时装备另一件主动装备时，开启技能会一并触发那件装备。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="技能类型" pValue="主动技能" />
    <UnitProperty pKey="装备稀有度" pValue="传奇" />
    <UnitProperty pKey="每场使用次数" pValue="3 次" />
    <UnitProperty pKey="技能冷却时间" pValue="2 秒" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
import unitData from "@/assets/unit-data/0708-Blizzard-Axe.json";

const tableExtraInfo = [
    {
        "column": 7,
        "type": "cost",
        "icon": "Shiny_Ore",
        "noGoldPass": true
    },
    {
        "column": 8,
        "type": "cost",
        "icon": "Glowy_Ore",
        "noGoldPass": true
    },
    {
        "column": 9,
        "type": "cost",
        "icon": "Starry_Ore",
        "noGoldPass": true
    }
];
</script>

<UnitTable :tableExtraInfo="tableExtraInfo">

| 等级 | 暴雪<br>持续时间 | 暴雪<br>每秒伤害 | 暴雪半径<br>（格） | 减速幅度 | 英雄<br>每秒伤害增加 | 英雄<br>生命值增加 | 升级费用 | 升级费用 | 升级费用 | 所需<br>铁匠铺等级 | 所需<br>大本等级 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4.5秒 | 40 - 110 | 6 | 25% - 45% | 35 | 150 | \ | \ | \ | 1 | 8 |
| 2 | 4.5秒 | 40 - 110 | 6 | 25% - 45% | 42 | 300 | 120 | \ | \ | 1 | 8 |
| 3 | 5秒 | 40 - 145 | 6 | 25% - 45% | 49 | 450 | 240 | 20 | \ | 1 | 8 |
| 4 | 5秒 | 40 - 145 | 6 | 25% - 45% | 56 | 600 | 400 | \ | \ | 1 | 8 |
| 5 | 5秒 | 40 - 145 | 6 | 25% - 45% | 63 | 750 | 600 | \ | \ | 1 | 8 |
| 6 | 5秒 | 40 - 160 | 6 | 25% - 45% | 70 | 900 | 840 | 50 | \ | 1 | 8 |
| 7 | 5秒 | 40 - 160 | 6 | 25% - 45% | 77 | 1050 | 1120 | \ | \ | 1 | 8 |
| 8 | 5秒 | 40 - 160 | 6 | 25% - 45% | 84 | 1200 | 1440 | \ | \ | 1 | 8 |
| 9 | 5秒 | 40 - 190 | 7 | 25% - 50% | 91 | 1350 | 1800 | 100 | 10 | 1 | 8 |
| 10 | 5秒 | 40 - 190 | 7 | 25% - 50% | 98 | 1500 | 1900 | \ | \ | 1 | 8 |
| 11 | 5秒 | 40 - 190 | 7 | 25% - 50% | 105 | 1650 | 2000 | \ | \ | 1 | 8 |
| 12 | 5.5秒 | 40 - 215 | 7 | 25% - 50% | 112 | 1800 | 2100 | 250 | 15 | 1 | 8 |
| 13 | 5.5秒 | 40 - 215 | 7 | 25% - 50% | 119 | 1950 | 2200 | \ | \ | 1 | 8 |
| 14 | 5.5秒 | 40 - 215 | 7 | 25% - 50% | 126 | 2100 | 2300 | \ | \ | 1 | 8 |
| 15 | 5.5秒 | 40 - 240 | 7 | 25% - 50% | 133 | 2250 | 2400 | 450 | 30 | 1 | 8 |
| 16 | 5.5秒 | 40 - 240 | 7 | 25% - 50% | 140 | 2400 | 2500 | \ | \ | 3 | 10 |
| 17 | 5.5秒 | 40 - 240 | 7 | 25% - 50% | 147 | 2550 | 2600 | \ | \ | 3 | 10 |
| 18 | 5.5秒 | 40 - 260 | 8 | 30% - 55% | 154 | 2700 | 2700 | 600 | 50 | 3 | 10 |
| 19 | 5.5秒 | 40 - 260 | 8 | 30% - 55% | 161 | 2850 | 2800 | \ | \ | 5 | 12 |
| 20 | 5.5秒 | 40 - 260 | 8 | 30% - 55% | 168 | 3000 | 2900 | \ | \ | 5 | 12 |
| 21 | 6秒 | 40 - 295 | 8 | 30% - 55% | 175 | 3150 | 3000 | 650 | 90 | 5 | 12 |
| 22 | 6秒 | 40 - 295 | 8 | 30% - 55% | 182 | 3300 | 3100 | \ | \ | 7 | 14 |
| 23 | 6秒 | 40 - 295 | 8 | 30% - 55% | 189 | 3450 | 3200 | \ | \ | 7 | 14 |
| 24 | 6秒 | 40 - 305 | 8 | 30% - 55% | 196 | 3600 | 3300 | 700 | 110 | 7 | 14 |
| 25 | 6秒 | 40 - 305 | 8 | 30% - 55% | 205 | 3800 | 3400 | \ | \ | 8 | 15 |
| 26 | 6秒 | 40 - 305 | 8 | 30% - 55% | 215 | 4000 | 3500 | \ | \ | 8 | 15 |
| 27 | 6秒 | 40 - 340 | 9 | 35% - 60% | 224 | 4200 | 3600 | 730 | 125 | 8 | 15 |
| 28 | 6秒 | 40 - 340 | 9 | 35% - 60% | 233 | 4400 | 3700 | \ | \ | 9 | 16 |
| 29 | 6秒 | 40 - 340 | 9 | 35% - 60% | 243 | 4600 | 3800 | \ | \ | 9 | 16 |
| 30 | 6秒 | 40 - 375 | 9 | 35% - 60% | 252 | 4800 | 3900 | 760 | 135 | 9 | 16 |
| 31 | 6秒 | 40 - 375 | 9 | 35% - 60% | 261 | 5000 | 4000 | \ | \ | 11 | 18 |
| 32 | 6秒 | 40 - 375 | 9 | 35% - 60% | 271 | 5200 | 4100 | \ | \ | 11 | 18 |
| 33 | 6秒 | 40 - 400 | 9 | 35% - 60% | 280 | 5400 | 4200 | 790 | 140 | 11 | 18 |
</UnitTable>

从 1 级升到 33 级共需 79,760 闪亮矿石、5,100 璀璨矿石和 705 星辉矿石。28–30 级需要 16 本和 9 级[铁匠铺](/upgrade/0488-Blacksmith)，31–33 级需要 18 本和 11 级铁匠铺。

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/12/11">
        <TimelineRow>修复暴雪战斧的数值显示错误。33 级暴雪的每秒伤害由 40–350 更正为 40–400，半径由 8 格更正为 9 格，减速幅度由 30%–55% 更正为 35%–60%。 <a href="https://x.com/ClashofClans/status/2131293690912190666" target="_blank" rel="noopener noreferrer">官方公告</a> · <a href="https://clashofclans.fandom.com/wiki/Blizzard_Axe?diff=627104&amp;oldid=627098" target="_blank" rel="noopener noreferrer">维基修订</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/12/10">
        <TimelineRow>暴雪战斧在铸造活动中首次开放，最高可升至 33 级。 <a href="https://supercell.com/en/games/clashofclans/blog/news/fire-up-the-forge-its-time-for-the-craft-event/" target="_blank" rel="noopener noreferrer">活动公告</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：{{ unitData.sync.syncedOn }} · <a href="https://supercell.com/en/games/clashofclans/zh-hans/blog/news/an-all-new-equipment-rarity-is-coming-to-clash-of-clans/" target="_blank" rel="noopener noreferrer">Supercell 装备公告</a> · <a :href="unitData.sync.sourceUrl" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

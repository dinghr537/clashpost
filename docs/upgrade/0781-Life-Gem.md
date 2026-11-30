---
title: "部落冲突 coc 生命宝石装备升级数据"
navTitle: "生命宝石"
shownTitle: "生命宝石"
description: "生命宝石是大守护者的两件初始装备之一。生命宝石装备可以在大守护者周围投射出魔法光环，当我方部队在光环内时，它们会获得额外的生命值。当守护者学徒的光环与生命宝石装备的光环叠加时，以加血百分比高的那个为准。"
module: upgrade-home
imgFolder: home_heroes/0781
wiki: https://clashofclans.fandom.com/wiki/Life_Gem
canonical: /upgrade/0781-Life-Gem
dataSyncedOn: 2026-10-13
dataVersionUpdatedOn: 2026-11-16
---

<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Life_Gem_info.png" :imgAlt="$frontmatter.navTitle" description="附近友军单位获得额外生命值。" />

<SmallTitle>说明</SmallTitle>

1. 生命宝石是 [大守护者](/upgrade/0202-Grand-Warden) 的两件初始装备之一，另一件是 [永恒书卷](/upgrade/0780-Eternal-Tome)。
2. 生命宝石装备可以在大守护者周围投射出魔法光环，当我方部队在光环内时，它们会获得额外的生命值。
   - 光环不会影响攻城机器或图腾法术召唤的图腾。<small>（来源：<a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-sound-of-clash-update/" target="_blank" rel="noopener noreferrer">Supercell 四月更新公告</a>、<a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-february-update-has-escaped/" target="_blank" rel="noopener noreferrer">二月更新公告</a>）</small>
3. 生命宝石装备可以让大守护者自己获得更高的每秒伤害和生命值，但这不是光环的效果，是装备本身的属性。
4. 当 [守护者学徒](/upgrade/0089-Apprentice-Warden) 的光环与生命宝石装备的光环叠加时，以加血百分比高的那个为准。守护者学徒的光环在生命值更高的单位上会更强，因为守护者学徒的加血没有上限。
5. 什么是加血上限呢？18 级生命宝石的加血比例为 120%，上限为 1 200。100 血的部队会增加 120 血；10 000 血的部队按比例本应增加 12 000 血，但受到上限限制，实际只增加 1 200 血。
6. 生命宝石的光环最多影响合计 260 人口的部队；超过上限时，优先作用于单个占用人口最高的单位。<small>（来源：<a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-clash-of-titans-update-is-rolling-out/" target="_blank" rel="noopener noreferrer">Supercell 19 本更新公告</a>）</small>

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="技能类型" pValue="被动技能" />
    <UnitProperty pKey="装备稀有度" pValue="普通" />
    <UnitProperty pKey="解锁条件" pValue="有大守护者即可" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
const tableExtraInfo = [
    {
        "column": 5,
        "type": "cost",
        "icon": "Shiny_Ore",
        "noGoldPass": true
    },
    {
        "column": 6,
        "type": "cost",
        "icon": "Glowy_Ore",
        "noGoldPass": true
    }
];
</script>

<UnitTable :tableExtraInfo="tableExtraInfo">

| 等级 |光环加血<br>百分比|光环加血<br>上限|英雄每秒<br>伤害增加|英雄生命值<br>增加|升级费用|升级费用|所需<br>铁匠铺等级|所需<br>大本等级|
| ---- |       ---      |      ---      |        ---        |       ---      |   ---  |  ---  |       ---       |       ---     |
| 1 | 50% | 640 | 11 | 170 | \ | \ | 1 | 11 |
| 2 | 50% | 640 | 13 | 184 | 120 | \ | 1 | 8 |
| 3 | 60% | 750 | 16 | 195 | 240 | 20 | 1 | 8 |
| 4 | 60% | 750 | 19 | 205 | 400 | \ | 1 | 8 |
| 5 | 60% | 750 | 21 | 217 | 600 | \ | 1 | 8 |
| 6 | 75% | 830 | 23 | 230 | 840 | 100 | 1 | 8 |
| 7 | 75% | 830 | 25 | 255 | 1120 | \ | 1 | 8 |
| 8 | 75% | 830 | 27 | 282 | 1440 | \ | 1 | 8 |
| 9 | 90% | 930 | 32 | 311 | 1800 | 200 | 1 | 8 |
| 10 | 90% | 930 | 36 | 344 | 1900 | \ | 3 | 10 |
| 11 | 90% | 930 | 43 | 381 | 2000 | \ | 3 | 10 |
| 12 | 100% | 1010 | 47 | 398 | 2100 | 400 | 3 | 10 |
| 13 | 100% | 1010 | 53 | 415 | 2200 | \ | 5 | 12 |
| 14 | 100% | 1010 | 57 | 432 | 2300 | \ | 5 | 12 |
| 15 | 110% | 1120 | 61 | 449 | 2400 | 600 | 5 | 12 |
| 16 | 110% | 1120 | 66 | 466 | 2500 | \ | 7 | 14 |
| 17 | 110% | 1120 | 70 | 483 | 2600 | \ | 7 | 14 |
| 18 | 120% | 1200 | 75 | 500 | 2700 | 600 | 7 | 14 |
</UnitTable>

注意：

1. 如果升级费用中有多种资源，则同时需要多种资源才能升级。<br>
2. 如果玩家升级到了 11 本并解锁了大守护者，即使玩家没有马上升 [铁匠铺](/upgrade/0488-Blacksmith) 也可以升级生命宝石装备。

<SmallTitle>装备的初始等级</SmallTitle>

在 2023 年 12 月装备系统发布时，已解锁大守护者的玩家会有一个初始的装备等级，并且不需要解锁铁匠铺。装备等级与玩家的英雄等级相关，具体如下表。

<Table maxWidth="25rem">

| 大守护者等级 | 生命宝石等级 |
|     ---     |     ---     |
|    1 - 3    |      1      |
|    4 - 5    |      2      |
|    6 - 7    |      3      |
|    8 - 9    |      4      |
|   10 - 11   |      5      |
|   12 - 13   |      6      |
|   14 - 15   |      7      |
|   16 - 20   |      8      |
|   21 - 30   |      9      |
|   31 - 35   |     10      |
|   36 - 40   |     11      |
|   41 - 45   |     12      |
|   46 - 50   |     13      |
|   51 - 55   |     14      |
|   56 - 65   |     15      |
</Table>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/11/16">
        <TimelineRow>19 本更新：生命宝石的光环最多影响合计 260 人口的部队。<a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-clash-of-titans-update-is-rolling-out/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/04/27">
        <TimelineRow>生命宝石效果不再影响攻城机器。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-sound-of-clash-update/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/01/12">
        <TimelineRow>1 ~ 18 级生命宝石装备的光环加血百分比、光环加血上限、英雄生命值增加值提升。</TimelineRow>
        <TimelineRow>4 ~ 18 级生命宝石装备的英雄每秒伤害增加值提升。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2025/02/10">
        <TimelineRow>所有等级生命宝石装备的光环加血上限、英雄每秒伤害增加值和英雄生命值增加值提升。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2024/09/09">
        <TimelineRow>所有等级生命宝石装备的光环加血上限提升。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2023/12/12">
        <TimelineRow>游戏新增装备系统，生命宝石是第一批推出的装备。</TimelineRow>
    </TimelineItem>
    <TimelineItem :historyBottom="true" />
</Timeline>
<p><small>数值核对：2026-10-13 · <a href="https://clashofclans.fandom.com/wiki/Life_Gem?oldid=623272" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。部分附加字段沿用原记录。</small></p>

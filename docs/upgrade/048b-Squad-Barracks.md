---
title: "部落冲突 小队训练营升级数据"
navTitle: "小队训练营"
shownTitle: "小队训练营"
englishName: "Squad Barracks"
description: "小队训练营的属性、解锁条件和升级数据。"
module: upgrade-home
wiki: https://clashofclans.fandom.com/wiki/Squad_Barracks
canonical: /upgrade/048b-Squad-Barracks
dataVersionUpdatedOn: 2026-11-17
---

<UnitInfo folder="" imgSrc="/images/th19/048b-Squad-Barracks/level_12.webp" :imgAlt="$frontmatter.navTitle" />

<SmallTitle>各等级图片</SmallTitle>

<Panel>
    <UnitImgGroup folder="">
        <UnitImg imgTitle="1 级" imgSrc="/images/th19/048b-Squad-Barracks/level_1.webp" />
        <UnitImg imgTitle="2 级" imgSrc="/images/th19/048b-Squad-Barracks/level_2.webp" />
        <UnitImg imgTitle="3 级" imgSrc="/images/th19/048b-Squad-Barracks/level_3.webp" />
        <UnitImg imgTitle="4 级" imgSrc="/images/th19/048b-Squad-Barracks/level_4.webp" />
        <UnitImg imgTitle="5 级" imgSrc="/images/th19/048b-Squad-Barracks/level_5.webp" />
        <UnitImg imgTitle="6 级" imgSrc="/images/th19/048b-Squad-Barracks/level_6.webp" />
        <UnitImg imgTitle="7 级" imgSrc="/images/th19/048b-Squad-Barracks/level_7.webp" />
        <UnitImg imgTitle="8 级" imgSrc="/images/th19/048b-Squad-Barracks/level_8.webp" />
        <UnitImg imgTitle="9 级" imgSrc="/images/th19/048b-Squad-Barracks/level_9.webp" />
        <UnitImg imgTitle="10 级" imgSrc="/images/th19/048b-Squad-Barracks/level_10.webp" />
        <UnitImg imgTitle="11 级" imgSrc="/images/th19/048b-Squad-Barracks/level_11.webp" />
        <UnitImg imgTitle="12 级" imgSrc="/images/th19/048b-Squad-Barracks/level_12.webp" />
    </UnitImgGroup>
</Panel>

<SmallTitle>建筑数量对照表</SmallTitle>

<BuildingNum>
    <BuildingNumRow title="大本等级" num="1 - 7, 8 - 19" />
    <BuildingNumRow title="建筑数量" num="0, 1" />
</BuildingNum>

<SmallTitle>重要说明</SmallTitle>

8 本可建造小队训练营，之后每升一级训练营就开放一种新小队。出战成员沿用玩家的兵种研究等级，尚未解锁的兵种以 1 级出战。小队只能由自己部署，不能捐赠。到 19 本后可研究小队，升至 2 级即可获得小队能力。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="占地面积" pValue="3×3" />
    <UnitProperty pKey="所需大本等级" pValue="8" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
const tableExtraInfo = [
    {
        "column": 2,
        "type": "cost",
        "gpClass": "building",
        "icon": "Elixir"
    },
    {
        "column": 3,
        "type": "time",
        "gpClass": "building"
    },
    {
        "column": 4,
        "type": "exp",
        "icon": "Exp"
    }
];
</script>

<UnitTable :tableExtraInfo="tableExtraInfo">

| 等级 | 生命值 | 升级费用 | 升级时间 | 升级后可<br>获得的经验 | 所需大本等级 | 解锁的小队 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 500 | 1700000 | 2,0,0,0 |  | 8 | [野蛮人弓箭手小队](/upgrade/0020-Barch-Squad) |
| 2 | 560 | 3000000 | 3,0,0,0 |  | 9 | [巨人法师小队](/upgrade/0021-Giant-Wizard-Squad) |
| 3 | 620 | 3800000 | 5,0,0,0 |  | 10 | [炸弹人小队](/upgrade/0022-Wall-Breaker-Squad) |
| 4 | 680 | 6000000 | 6,0,0,0 |  | 11 | [亡灵小队](/upgrade/0023-Minion-Squad) |
| 5 | 740 | 7500000 | 7,0,0,0 |  | 12 | [气球兵小队](/upgrade/0024-Balloon-Squad) |
| 6 | 800 | 10000000 | 7,12,0,0 |  | 13 | [女巫戈仑小队](/upgrade/0025-Golem-Witch-Squad) |
| 7 | 860 | 12500000 | 8,0,0,0 |  | 14 | [野猪骑士小队](/upgrade/0026-Hog-Rider-Squad) |
| 8 | 920 | 15000000 | 9,12,0,0 |  | 15 | [掘地矿工小队](/upgrade/0027-Miner-Squad) |
| 9 | 980 | 16000000 | 10,0,0,0 |  | 16 | [天使小队](/upgrade/0028-Healer-Squad) |
| 10 | 1040 | 20000000 | 11,0,0,0 |  | 17 | [皮卡泰坦小队](/upgrade/0029-PEKKA-Titan-Squad) |
| 11 | 1100 | 26000000 | 13,12,0,0 |  | 18 | [飞龙小队](/upgrade/002a-Dragon-Squad) |
| 12 | 1160 | 32000000 | 16,0,0,0 |  | 19 | [飞龙宝宝小队](/upgrade/002b-Baby-Dragon-Squad) |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/11/16">
        <TimelineRow>新增小队训练营，共 12 级，每级解锁一种小队。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-clash-of-titans-update-is-rolling-out/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：2026-11-18 · <a href="https://clashofclans.fandom.com/wiki/Squad_Barracks?oldid=626398" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

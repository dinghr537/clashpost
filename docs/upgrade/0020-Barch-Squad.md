---
title: "部落冲突 野蛮人弓箭手小队升级数据"
navTitle: "野蛮人弓箭手小队"
shownTitle: "野蛮人弓箭手小队"
englishName: "Barch Squad"
description: "野蛮人弓箭手小队的属性、解锁条件和升级数据。"
module: upgrade-home
wiki: https://clashofclans.fandom.com/wiki/Barch_Squad
canonical: /upgrade/0020-Barch-Squad
dataVersionUpdatedOn: 2026-11-17
---

<UnitInfo folder="" imgSrc="/images/th19/0020-Barch-Squad/icon.webp" :imgAlt="$frontmatter.navTitle" />

<SmallTitle>重要说明</SmallTitle>

在[小队训练营](/upgrade/048b-Squad-Barracks)解锁后，小队成员沿用对应兵种的研究等级。混合小队中尚未解锁的兵种以 1 级出战。小队不能捐赠，19 本可在[实验室](/upgrade/0483-Laboratory)研究小队能力。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="小队成员" pValue="野蛮人 ×15、弓箭手 ×15" />
    <UnitProperty pKey="所需小队训练营等级" pValue="1" />
    <UnitProperty pKey="所需大本等级" pValue="8" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
const tableExtraInfo = [{"column": 3, "type": "cost", "gpClass": "research", "icon": "Elixir"}, {"column": 4, "type": "time", "gpClass": "research"}];
</script>

<UnitTable :tableExtraInfo="tableExtraInfo">

| 小队等级 | 占用人口 | 小队能力 | 升级花费 | 升级时间 | 所需实验室等级 | 所需大本等级 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 15 | 无 | — | — | — | 8 |
| 2 | 15 | 每次范围攻击最多击中队内 6 个单位 | 23500000 | 11,0,0,0 | 17 | 19 |
| 3 | 15 | 每次范围攻击最多击中队内 5 个单位 | 32500000 | 15,12,0,0 | 17 | 19 |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/11/16">
        <TimelineRow>推出野蛮人弓箭手小队，共 3 级。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-clash-of-titans-update-is-rolling-out/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：2026-11-18 · <a href="https://clashofclans.fandom.com/wiki/Barch_Squad?oldid=626443" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

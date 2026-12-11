---
title: "部落冲突 皮卡泰坦小队升级数据"
navTitle: "皮卡泰坦小队"
shownTitle: "皮卡泰坦小队"
englishName: "P.E.K.K.A Titan Squad"
description: "皮卡泰坦小队的属性、解锁条件和升级数据。"
module: upgrade-home
wiki: https://clashofclans.fandom.com/wiki/P.E.K.K.A_Titan_Squad
canonical: /upgrade/0029-PEKKA-Titan-Squad
dataVersionUpdatedOn: 2026-11-17
---

<UnitInfo folder="" imgSrc="/images/th19/0029-PEKKA-Titan-Squad/icon.webp" :imgAlt="$frontmatter.navTitle" />

<SmallTitle>重要说明</SmallTitle>

在[小队训练营](/upgrade/048b-Squad-Barracks)解锁后，小队成员沿用对应兵种的研究等级。混合小队中尚未解锁的兵种以 1 级出战。小队不能捐赠，19 本可在[实验室](/upgrade/0483-Laboratory)研究小队能力。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="小队成员" pValue="皮卡超人 ×1、雷霆泰坦 ×1" />
    <UnitProperty pKey="所需小队训练营等级" pValue="10" />
    <UnitProperty pKey="所需大本等级" pValue="17" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
const tableExtraInfo = [{"column": 3, "type": "cost", "gpClass": "research", "icon": "Elixir"}, {"column": 4, "type": "time", "gpClass": "research"}];
</script>

<UnitTable :tableExtraInfo="tableExtraInfo">

| 小队等级 | 占用人口 | 小队能力 | 升级花费 | 升级时间 | 所需实验室等级 | 所需大本等级 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 46 | 无 | — | — | — | 17 |
| 2 | 46 | 全队攻击同一目标 | 28000000 | 13,6,0,0 | 17 | 19 |
| 3 | 44 | 全队攻击同一目标 | 32000000 | 15,6,0,0 | 17 | 19 |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/11/16">
        <TimelineRow>推出皮卡泰坦小队，共 3 级。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-clash-of-titans-update-is-rolling-out/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：2026-11-18 · <a href="https://clashofclans.fandom.com/wiki/P.E.K.K.A_Titan_Squad?oldid=626440" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

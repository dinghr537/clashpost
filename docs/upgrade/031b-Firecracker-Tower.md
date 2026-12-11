---
title: "部落冲突 烟花炮手塔升级数据"
navTitle: "烟花炮手塔"
shownTitle: "烟花炮手塔"
englishName: "Firecracker Tower"
description: "烟花炮手塔的属性、解锁条件和升级数据。"
module: upgrade-home
wiki: https://clashofclans.fandom.com/wiki/Firecracker_Tower
canonical: /upgrade/031b-Firecracker-Tower
dataVersionUpdatedOn: 2026-12-08
---

<UnitInfo folder="" imgSrc="/images/th19/031b-Firecracker-Tower/level_2.webp" :imgAlt="$frontmatter.navTitle" />

<SmallTitle>各等级图片</SmallTitle>

<Panel>
    <UnitImgGroup folder="">
        <UnitImg imgTitle="1 级" imgSrc="/images/th19/031b-Firecracker-Tower/level_1.webp" />
        <UnitImg imgTitle="2 级" imgSrc="/images/th19/031b-Firecracker-Tower/level_2.webp" />
    </UnitImgGroup>
</Panel>

<SmallTitle>建筑数量对照表</SmallTitle>

<BuildingNum>
    <BuildingNumRow title="大本等级" num="1 - 18, 19" />
    <BuildingNumRow title="建筑数量" num="0, 2" />
</BuildingNum>

<SmallTitle>重要说明</SmallTitle>

每座烟花炮手塔由一座 21 级箭塔和一座 7 级投石炮合并而成，19 本最多拥有两座。火箭可命中 10 格内的地面或空中目标。命中时先造成范围伤害，然后向目标后方散射火花。自 12 月 8 日维护起，1 格范围内的目标不会再同时受到攻击和法术溅射的重叠伤害。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="占地面积" pValue="3×3" />
    <UnitProperty pKey="攻击目标" pValue="地面和空中" />
    <UnitProperty pKey="伤害类型" pValue="范围伤害" />
    <UnitProperty pKey="射程" pValue="10 格" />
    <UnitProperty pKey="攻击间隔" pValue="1.792 秒" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
const tableExtraInfo = [
    {
        "column": 5,
        "type": "cost",
        "gpClass": "building",
        "icon": "Gold"
    },
    {
        "column": 6,
        "type": "time",
        "gpClass": "building"
    },
    {
        "column": 7,
        "type": "exp",
        "icon": "Exp"
    }
];
</script>

带星号的火箭和火花伤害范围暂列维护前的数值。

<UnitTable :tableExtraInfo="tableExtraInfo">

| 等级 | 每秒伤害 | 火箭每次伤害 | 火花伤害范围 | 生命值 | 升级费用 | 升级时间 | 升级后可<br>获得的经验 | 所需大本等级 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 300 | 365–483.84<span class="cp-outdated"></span> | 190–365<span class="cp-outdated"></span> | 6500 | 31000000 | 14,12,0,0 |  | 19 |
| 2 | 310 | 385–501.76<span class="cp-outdated"></span> | 200–385<span class="cp-outdated"></span> | 6700 | 32000000 | 15,0,0,0 |  | 19 |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/12/08">
        <TimelineRow>调整 1 格内的溅射判定。1 级每秒伤害从 270 提高到 300，2 级从 280 提高到 310。 <a href="https://x.com/ClashofClans/status/2130195791004471352" target="_blank" rel="noopener noreferrer">官方维护公告</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/11/16">
        <TimelineRow>19 本新增烟花炮手塔，共 2 级，由 21 级箭塔和 7 级投石炮合并而成。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-clash-of-titans-update-is-rolling-out/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/11/13">
        <TimelineRow>公布烟花炮手塔。 <a href="https://clashofclans.fandom.com/wiki/Firecracker_Tower?oldid=626944#History" target="_blank" rel="noopener noreferrer">维基记录</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：每秒伤害由玩家提供（2026-12-10）。其他表格数值取自<a href="https://clashofclans.fandom.com/wiki/Firecracker_Tower?oldid=626491" target="_blank" rel="noopener noreferrer">部落冲突维基</a>（2026-11-18）。</small></p>

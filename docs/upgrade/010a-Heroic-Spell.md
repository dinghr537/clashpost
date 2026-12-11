---
title: "部落冲突 英勇法术升级数据"
navTitle: "英勇法术"
shownTitle: "英勇法术"
englishName: "Heroic Spell"
description: "英勇法术的属性、解锁条件和升级数据。"
module: upgrade-home
wiki: https://clashofclans.fandom.com/wiki/Heroic_Spell
canonical: /upgrade/010a-Heroic-Spell
dataVersionUpdatedOn: 2026-11-17
---

<UnitInfo folder="" imgSrc="/images/th19/010a-Heroic-Spell/icon.webp" :imgAlt="$frontmatter.navTitle" />

<SmallTitle>重要说明</SmallTitle>

英勇法术仅作用于进攻方。范围内的地面部队可以穿墙，离开范围 1 秒后法术效果消失。受影响的单位获得减伤和移速加成，英雄、战宠和优先攻击特定建筑的兵种使用表中较低的移速加成。攻城机器和图腾不受影响。表中移动速度每增加 8 点，相当于每秒多移动 1 格。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="法术半径" pValue="5 格" />
    <UnitProperty pKey="作用目标" pValue="地面和空中" />
    <UnitProperty pKey="法术空间" pValue="2" />
    <UnitProperty pKey="所需法术工厂等级" pValue="10" />
    <UnitProperty pKey="所需大本等级" pValue="17" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
const tableExtraInfo = [{"column": 5, "type": "cost", "gpClass": "research", "icon": "Elixir"}, {"column": 6, "type": "time", "gpClass": "research"}];
</script>

<UnitTable :tableExtraInfo="tableExtraInfo">

| 等级 | 伤害减免 | 部队移速加成 | 英雄等移速加成 | 持续时间（秒） | 升级花费 | 升级时间 | 所需实验室等级 | 所需大本等级 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 34% | +5 | +2 | 9.75 | — | — | — | 17 |
| 2 | 36% | +6 | +3 | 10.75 | 21000000 | 13,0,0,0 | 15 | 17 |
| 3 | 38% | +7 | +3 | 11.75 | 25500000 | 14,0,0,0 | 16 | 18 |
| 4 | 40% | +8 | +4 | 12.75 | 32000000 | 15,12,0,0 | 17 | 19 |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/11/16">
        <TimelineRow>新增英勇法术，共 4 级。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-clash-of-titans-update-is-rolling-out/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/11/13">
        <TimelineRow>公布英勇法术。 <a href="https://clashofclans.fandom.com/wiki/Heroic_Spell?oldid=626882#History" target="_blank" rel="noopener noreferrer">维基记录</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：2026-11-18 · <a href="https://clashofclans.fandom.com/wiki/Heroic_Spell?oldid=626426" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

---
title: "部落冲突 coc 大象骑士升级数据"
navTitle: "大象骑士"
shownTitle: "大象骑士"
englishName: "Elephant Rider"
description: "大象骑士被击倒后，大象和骑手会分开作战。大象继续冲向防御建筑，骑手攻击附近目标。"
module: upgrade-temp
imgFolder: temp_troops/0e1e
wiki: https://clashofclans.fandom.com/wiki/Elephant_Rider
canonical: /upgrade/0e1e-Elephant-Rider
dataSyncedOn: 2026-10-13
---

<script setup>
const tableExtraInfo0 = [];
</script>

<SwitchTabs contentClass="cp-unit-items" :stickyTabs="true" :pageTabs="true">
    <SwitchTab tabId="cp-unit-item-0" :activeTab="true">大象骑士</SwitchTab>
    <SwitchTab tabId="cp-unit-item-1">大象</SwitchTab>
    <SwitchTab tabId="cp-unit-item-2">骑手</SwitchTab>
</SwitchTabs>

<SwitchTabGroup id="cp-unit-item-0" class="cp-unit-items">
<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Elephant_Rider1.png" :imgAlt="$frontmatter.navTitle" :isSmallImg="true" />

<SmallTitle>分离后的外观</SmallTitle>

<Panel>
    <UnitImgGroup :folder="$frontmatter.imgFolder">
        <UnitImg imgTitle="大象（1–18 级）" imgSrc="Elephant1.png" />
        <UnitImg imgTitle="骑手（1–18 级）" imgSrc="Rider1.png" />
    </UnitImgGroup>
</Panel>

<SmallTitle>重要说明</SmallTitle>

1. 大象骑士优先攻击防御建筑，对城墙造成 20 倍伤害。
2. 大象骑士被击倒后，大象和骑手会分开作战。大象继续攻击防御建筑，骑手则攻击附近目标。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="攻击偏好" pValue="防御建筑" />
    <UnitProperty pKey="伤害倍率" pValue="城墙 (伤害 ×20)" />
    <UnitProperty pKey="攻击方式" pValue="范围伤害 (仅地面)" />
    <UnitProperty pKey="占据人口" pValue="24" />
    <UnitProperty pKey="移动速度" pValue="2.5 格/秒" />
    <UnitProperty pKey="攻击间隔" pValue="1.4秒" />
    <UnitProperty pKey="射程" pValue="0.8格" />
    <UnitProperty pKey="伤害半径" pValue="1.5格" />
    <UnitProperty pKey="特殊能力" pValue="大爆炸" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<UnitTable :tableExtraInfo="tableExtraInfo0">

| 等级 | 每秒伤害 | 每次伤害 | 生命值 | 所需<br>大本等级 |
| --- | --- | --- | --- | --- |
| 1 | 40 | 56 | 750 | 1 |
| 2 | 50 | 70 | 900 | 2 |
| 3 | 60 | 84 | 1050 | 3 |
| 4 | 75 | 105 | 1300 | 4 |
| 5 | 85 | 119 | 1550 | 5 |
| 6 | 105 | 147 | 1950 | 6 |
| 7 | 125 | 175 | 2300 | 7 |
| 8 | 150 | 210 | 2800 | 8 |
| 9 | 175 | 245 | 3300 | 9 |
| 10 | 210 | 294 | 3950 | 10 |
| 11 | 235 | 329 | 4450 | 11 |
| 12 | 270 | 378 | 5100 | 12 |
| 13 | 305 | 427 | 5700 | 13 |
| 14 | 345 | 483 | 6500 | 14 |
| 15 | 385 | 539 | 7300 | 15 |
| 16 | 440 | 616 | 8250 | 16 |
| 17 | 495 | 693 | 9300 | 17 |
| 18 | 560 | 784 | 10500 | 18 |
</UnitTable>
</SwitchTabGroup>

<SwitchTabGroup id="cp-unit-item-1" class="cp-unit-items">
<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Elephant1.png" imgAlt="大象" :isSmallImg="true" />

<SmallTitle>重要说明</SmallTitle>

与骑手分离后，大象仍会优先冲向防御建筑，并破坏沿途的城墙。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="攻击偏好" pValue="防御建筑" />
    <UnitProperty pKey="伤害倍率" pValue="对城墙造成 20 倍伤害" />
    <UnitProperty pKey="攻击方式" pValue="范围伤害，仅地面" />
    <UnitProperty pKey="占据人口" pValue="20" />
    <UnitProperty pKey="移动速度" pValue="2.5 格/秒" />
    <UnitProperty pKey="攻击间隔" pValue="1.4 秒" />
    <UnitProperty pKey="射程" pValue="0.8 格" />
    <UnitProperty pKey="伤害半径" pValue="1.5 格" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<UnitTable>

| 等级 | 每秒伤害 | 每次伤害 | 生命值 |
| --- | --- | --- | --- |
| 1 | 10 | 14 | 450 |
| 2 | 13 | 18.2 | 600 |
| 3 | 18 | 25.2 | 700 |
| 4 | 22 | 30.8 | 850 |
| 5 | 28 | 39.2 | 1000 |
| 6 | 35 | 49 | 1300 |
| 7 | 42 | 58.8 | 1550 |
| 8 | 48 | 67.2 | 1850 |
| 9 | 55 | 77 | 2200 |
| 10 | 65 | 91 | 2700 |
| 11 | 75 | 105 | 3050 |
| 12 | 85 | 119 | 3500 |
| 13 | 100 | 140 | 3900 |
| 14 | 110 | 154 | 4450 |
| 15 | 125 | 175 | 5000 |
| 16 | 140 | 196 | 5650 |
| 17 | 160 | 224 | 6400 |
| 18 | 180 | 252 | 7200 |
</UnitTable>
</SwitchTabGroup>

<SwitchTabGroup id="cp-unit-item-2" class="cp-unit-items">
<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Rider1.png" imgAlt="骑手" :isSmallImg="true" />

<SmallTitle>重要说明</SmallTitle>

与大象分离后，骑手会挥动武器，对附近的地面目标造成范围伤害。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="攻击偏好" pValue="无" />
    <UnitProperty pKey="攻击方式" pValue="范围伤害，仅地面" />
    <UnitProperty pKey="占据人口" pValue="10" />
    <UnitProperty pKey="移动速度" pValue="2 格/秒" />
    <UnitProperty pKey="攻击间隔" pValue="1.2 秒" />
    <UnitProperty pKey="射程" pValue="0.5 格" />
    <UnitProperty pKey="伤害半径" pValue="1.5 格" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<UnitTable>

| 等级 | 每秒伤害 | 每次伤害 | 生命值 |
| --- | --- | --- | --- |
| 1 | 22 | 26.4 | 220 |
| 2 | 28 | 33.6 | 280 |
| 3 | 33 | 39.6 | 340 |
| 4 | 42 | 50.4 | 420 |
| 5 | 50 | 60 | 500 |
| 6 | 65 | 78 | 630 |
| 7 | 78 | 93.6 | 760 |
| 8 | 92 | 110.4 | 920 |
| 9 | 108 | 129.6 | 1100 |
| 10 | 130 | 156 | 1350 |
| 11 | 145 | 174 | 1500 |
| 12 | 170 | 204 | 1700 |
| 13 | 190 | 228 | 1900 |
| 14 | 215 | 258 | 2150 |
| 15 | 245 | 294 | 2450 |
| 16 | 275 | 330 | 2750 |
| 17 | 310 | 372 | 3100 |
| 18 | 350 | 420 | 3500 |
</UnitTable>
</SwitchTabGroup>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/08/12">
        <TimelineRow>大象骑士在神勇奖章活动中开放。 <a href="https://supercell.com/en/games/clashofclans/blog/news/the-awesome-medal-event-is-here/" target="_blank" rel="noopener noreferrer">活动公告</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：本体 2026-10-13，分离单位 2026-12-11 · <a href="https://clashofclans.fandom.com/wiki/Elephant_Rider?oldid=625068" target="_blank" rel="noopener noreferrer">部落冲突维基</a> · <a href="https://clashofclans.fandom.com/wiki/Elephant_Rider/Elephant?oldid=625069" target="_blank" rel="noopener noreferrer">大象</a> · <a href="https://clashofclans.fandom.com/wiki/Elephant_Rider/Rider?oldid=625043" target="_blank" rel="noopener noreferrer">骑手</a>。</small></p>

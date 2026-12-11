---
title: "部落冲突 coc 送葬者大雪怪升级数据"
navTitle: "送葬者大雪怪"
shownTitle: "送葬者大雪怪"
englishName: "Yeti Undertaker"
description: "送葬者大雪怪优先攻击防御建筑，被击倒时召唤黑暗骷髅兵，前两次倒下后还能复活。"
module: upgrade-temp
imgFolder: temp_troops/0e1c
wiki: https://clashofclans.fandom.com/wiki/Yeti_Undertaker
canonical: /upgrade/0e1c-Yeti-Undertaker
dataSyncedOn: 2026-10-13
---

<script setup>
const tableExtraInfo0 = [];
const tableExtraInfo1 = [];
</script>

<SwitchTabs contentClass="cp-unit-items" :stickyTabs="true" :pageTabs="true">
    <SwitchTab tabId="cp-unit-item-0" :activeTab="true">送葬者大雪怪</SwitchTab>
    <SwitchTab tabId="cp-unit-item-1">黑暗骷髅兵</SwitchTab>
</SwitchTabs>

<SwitchTabGroup id="cp-unit-item-0" class="cp-unit-items">
<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Yeti_Undertaker1.png" :imgAlt="$frontmatter.navTitle" :isSmallImg="true" />

<SmallTitle>召唤物外观</SmallTitle>

<Panel>
    <UnitImgGroup :folder="$frontmatter.imgFolder">
        <UnitImg imgTitle="黑暗骷髅兵（1–18 级）" imgSrc="Skeletons_of_Darkness1.png" />
    </UnitImgGroup>
</Panel>

<SmallTitle>重要说明</SmallTitle>

1. 送葬者大雪怪每次被击倒都会召唤 4 只黑暗骷髅兵。前两次被击倒后，它会恢复全部生命值并重新参战。
2. 友军阵亡的总人口达到 120、240 和 360 时，送葬者大雪怪的生命值和伤害会分三次提高。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="攻击偏好" pValue="防御建筑" />
    <UnitProperty pKey="伤害倍率" pValue="城墙 (伤害 ×5)" />
    <UnitProperty pKey="攻击方式" pValue="单体" />
    <UnitProperty pKey="占据人口" pValue="80" />
    <UnitProperty pKey="移动速度" pValue="3 格/秒" />
    <UnitProperty pKey="攻击间隔" pValue="1秒" />
    <UnitProperty pKey="射程" pValue="0.8 格" />
    <UnitProperty pKey="每次召唤黑暗骷髅兵" pValue="4 只" />
    <UnitProperty pKey="特殊技能" pValue="墓碑惊魂" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<UnitTable :tableExtraInfo="tableExtraInfo0">

| 等级 | 每秒伤害 | 每次伤害 | 生命值 | 黑暗骷髅兵等级 | 所需<br>大本等级 |
| --- | --- | --- | --- | --- | --- |
| 1 | 150 | 150 | 500 | 1 | 1 |
| 2 | 175 | 175 | 600 | 2 | 2 |
| 3 | 200 | 200 | 750 | 3 | 3 |
| 4 | 240 | 240 | 950 | 4 | 4 |
| 5 | 270 | 270 | 1200 | 5 | 5 |
| 6 | 300 | 300 | 1500 | 6 | 6 |
| 7 | 330 | 330 | 1800 | 7 | 7 |
| 8 | 360 | 360 | 2000 | 8 | 8 |
| 9 | 395 | 395 | 2200 | 9 | 9 |
| 10 | 435 | 435 | 3000 | 10 | 10 |
| 11 | 460 | 460 | 3450 | 11 | 11 |
| 12 | 500 | 500 | 3750 | 12 | 12 |
| 13 | 550 | 550 | 4000 | 13 | 13 |
| 14 | 620 | 620 | 4500 | 14 | 14 |
| 15 | 690 | 690 | 5000 | 15 | 15 |
| 16 | 760 | 760 | 5600 | 16 | 16 |
| 17 | 820 | 820 | 6400 | 17 | 17 |
| 18 | 880 | 880 | 7300 | 18 | 18 |
</UnitTable>

<SmallTitle>技能属性</SmallTitle>

<UnitTable :tableExtraInfo="tableExtraInfo1">

| 第一次生命值与伤害提升 | 第一次生命值与伤害提升 | 第二次生命值与伤害提升 | 第二次生命值与伤害提升 | 最高生命值与伤害增幅 | 最高生命值与伤害增幅 |
| --- | --- | --- | --- | --- | --- |
| 额外生命值 | 额外伤害 | 额外生命值 | 额外伤害 | 最高额外生命值 | 最高额外伤害 |
| 15% | 20% | 30% | 40% | 50% | 60% |
</UnitTable>
</SwitchTabGroup>

<SwitchTabGroup id="cp-unit-item-1" class="cp-unit-items">
<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Skeletons_of_Darkness1.png" imgAlt="黑暗骷髅兵" :isSmallImg="true" />

<SmallTitle>重要说明</SmallTitle>

送葬者大雪怪每次倒下时召唤 4 只黑暗骷髅兵，一场战斗最多召唤 3 批。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="攻击偏好" pValue="无" />
    <UnitProperty pKey="攻击方式" pValue="单体，仅地面" />
    <UnitProperty pKey="占据人口" pValue="20" />
    <UnitProperty pKey="移动速度" pValue="1.5 格/秒" />
    <UnitProperty pKey="攻击间隔" pValue="2 秒" />
    <UnitProperty pKey="射程" pValue="1 格" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<UnitTable>

| 等级 | 每秒伤害 | 每次伤害 | 生命值 |
| --- | --- | --- | --- |
| 1 | 待更新 | 待更新 | 待更新 |
| 2 | 待更新 | 待更新 | 待更新 |
| 3 | 60 | 120 | 650 |
| 4 | 70 | 140 | 800 |
| 5 | 80 | 160 | 1000 |
| 6 | 90 | 180 | 1250 |
| 7 | 100 | 200 | 1600 |
| 8 | 110 | 220 | 2150 |
| 9 | 120 | 240 | 2500 |
| 10 | 130 | 260 | 2900 |
| 11 | 140 | 280 | 3100 |
| 12 | 150 | 300 | 3500 |
| 13 | 165 | 330 | 3800 |
| 14 | 185 | 370 | 4250 |
| 15 | 205 | 410 | 4650 |
| 16 | 225 | 450 | 5050 |
| 17 | 245 | 490 | 5500 |
| 18 | 265 | 530 | 6250 |
</UnitTable>
</SwitchTabGroup>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/09/09">
        <TimelineRow>送葬者大雪怪在装备大爆炸奖章活动中开放。 <a href="https://supercell.com/en/games/clashofclans/blog/news/equipment-blast-medal-event/" target="_blank" rel="noopener noreferrer">活动公告</a></TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对：2026-12-11 · <a href="https://assets.clashk.ing/static_data.json" target="_blank" rel="noopener noreferrer">ClashKing 射程数据</a> · <a href="https://clashofclans.fandom.com/wiki/Yeti_Undertaker?oldid=625316" target="_blank" rel="noopener noreferrer">部落冲突维基</a> · <a href="https://clashofclans.fandom.com/wiki/Yeti_Undertaker/Skeletons_of_Darkness?oldid=625317" target="_blank" rel="noopener noreferrer">黑暗骷髅兵</a>。</small></p>

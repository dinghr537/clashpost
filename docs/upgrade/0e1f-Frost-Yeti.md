---
title: "部落冲突 冰霜大雪怪与小冰怪等级数据"
navTitle: "冰霜大雪怪"
shownTitle: "冰霜大雪怪"
englishName: "Frost Yeti"
description: "查询冰霜大雪怪各大本等级的伤害、生命值与召唤数量，以及小冰怪的冰冻时间和伤害。"
module: upgrade-temp
imgFolder: temp_troops/0e1f
wiki: https://clashofclans.fandom.com/wiki/Frost_Yeti
canonical: /upgrade/0e1f-Frost-Yeti
dataSyncedOn: 2026-12-05
---

冰霜大雪怪在 2026 年 12 月 4–5 日的兵种大狂欢活动中登场。它的等级跟随大本营，1–19 本分别对应 1–19 级。[官方活动日程](https://supercell.com/en/games/clashofclans/zh-hans/blog/news/%E5%86%AC%E6%97%A5-%E7%8C%8E%E5%9C%BA-%E5%BC%80%E5%90%AF/)

<SwitchTabs contentClass="cp-unit-items" :stickyTabs="true" :pageTabs="true">
    <SwitchTab tabId="cp-unit-item-0" :activeTab="true">冰霜大雪怪</SwitchTab>
    <SwitchTab tabId="cp-unit-item-1">小冰怪</SwitchTab>
</SwitchTabs>

<SwitchTabGroup id="cp-unit-item-0" class="cp-unit-items">
<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="/images/wiki/0e1f-Frost-Yeti/9ad9be6925-Frost_Yeti_info.png" imgAlt="背着圣诞树的冰霜大雪怪" />

冰霜大雪怪的近战攻击会让地面目标减速。它首次累计受到 300 点伤害时放出一只小冰怪，此后每受到 150 点伤害再放出一只，直至放完。被击倒时，剩余的小冰怪会一起出击。

<Panel>
    <UnitImgGroup :folder="$frontmatter.imgFolder">
        <UnitImg imgTitle="所有等级" imgSrc="/images/wiki/0e1f-Frost-Yeti/b5f85b0f40-Frost_Yeti1.png" />
    </UnitImgGroup>
</Panel>

<SmallTitle>基础属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="占据人口" pValue="26" />
    <UnitProperty pKey="攻击偏好" pValue="无" />
    <UnitProperty pKey="攻击方式" pValue="单体，仅地面" />
    <UnitProperty pKey="移动速度" pValue="1.5 格/秒" />
    <UnitProperty pKey="攻击间隔" pValue="1.792 秒" />
    <UnitProperty pKey="射程" pValue="0.8 格" />
    <UnitProperty pKey="减速效果" pValue="50%，持续 2 秒" />
</UnitProperties>

<SmallTitle>等级数据</SmallTitle>

<UnitTable>

| 等级 | 每秒伤害 | 每次伤害 | 生命值 | 小冰怪数量 | 所需大本等级 |
| --- | --- | --- | --- | --- | --- |
| 1 | 95 | 170.24 | 1800 | 6 | 1 |
| 2 | 110 | 197.12 | 2150 | 7 | 2 |
| 3 | 125 | 224 | 2700 | 9 | 3 |
| 4 | 150 | 268.8 | 3400 | 11 | 4 |
| 5 | 170 | 304.64 | 4300 | 14 | 5 |
| 6 | 190 | 340.48 | 5400 | 18 | 6 |
| 7 | 205 | 367.36 | 5800 | 19 | 7 |
| 8 | 210 | 376.32 | 5950 | 19 | 8 |
| 9 | 220 | 394.24 | 6050 | 20 | 9 |
| 10 | 225 | 403.2 | 6200 | 20 | 10 |
| 11 | 230 | 412.16 | 6300 | 21 | 11 |
| 12 | 235 | 421.12 | 6400 | 21 | 12 |
| 13 | 240 | 430.08 | 6500 | 21 | 13 |
| 14 | 245 | 439.04 | 6600 | 22 | 14 |
| 15 | 265 | 474.88 | 7000 | 23 | 15 |
| 16 | 280 | 501.76 | 7400 | 24 | 16 |
| 17 | 305 | 546.56 | 7900 | 26 | 17 |
| 18 | 330 | 591.36 | 8400 | 28 | 18 |
| 19 | 355 | 636.16 | 8900 | 29 | 19 |
</UnitTable>
</SwitchTabGroup>

<SwitchTabGroup id="cp-unit-item-1" class="cp-unit-items">
<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="/images/wiki/0e1f-Frost-Yeti/e3930b0d97-FrostYeti_Frostmite1.png" imgAlt="冰霜大雪怪召唤的小冰怪" :isSmallImg="true" />

小冰怪（Frostmite）优先扑向防御建筑，命中后造成一次范围伤害并冰冻周围目标，随后消失。对防御建筑造成 4 倍伤害，对资源建筑造成一半伤害。

<SmallTitle>基础属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="移动速度" pValue="3 格/秒" />
    <UnitProperty pKey="攻击目标" pValue="地面目标" />
    <UnitProperty pKey="射程" pValue="2 格" />
    <UnitProperty pKey="伤害半径" pValue="0.8 格" />
    <UnitProperty pKey="冰冻半径" pValue="4.5 格" />
</UnitProperties>

<SmallTitle>等级数据</SmallTitle>

<UnitTable>

| 等级 | 每次伤害 | 对防御建筑伤害 | 对资源建筑伤害 | 生命值 | 冰冻时间 |
| --- | --- | --- | --- | --- | --- |
| 1 | 45 | 180 | 22.5 | 85 | 1.25秒 |
| 2 | 53 | 212 | 26.5 | 100 | 1.45秒 |
| 3 | 60 | 240 | 30 | 125 | 1.65秒 |
| 4 | 72 | 288 | 36 | 160 | 2秒 |
| 5 | 81 | 324 | 40.5 | 200 | 2.25秒 |
| 6 | 90 | 360 | 45 | 250 | 2.5秒 |
| 7 | 105 | 420 | 52.5 | 280 | 3秒 |
| 8 | 111 | 444 | 55.5 | 290 | 3.15秒 |
| 9 | 114 | 456 | 57 | 300 | 3.35秒 |
| 10 | 120 | 480 | 60 | 310 | 3.5秒 |
| 11 | 123 | 492 | 61.5 | 320 | 3.65秒 |
| 12 | 129 | 516 | 64.5 | 325 | 3.75秒 |
| 13 | 132 | 528 | 66 | 335 | 3.9秒 |
| 14 | 135 | 540 | 67.5 | 340 | 4秒 |
| 15 | 150 | 600 | 75 | 370 | 4.5秒 |
| 16 | 165 | 660 | 82.5 | 400 | 5秒 |
| 17 | 180 | 720 | 90 | 430 | 5.5秒 |
| 18 | 195 | 780 | 97.5 | 460 | 6秒 |
| 19 | 210 | 840 | 105 | 490 | 6.5秒 |
</UnitTable>
</SwitchTabGroup>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/12/04">
        <TimelineRow>冰霜大雪怪在冬日猎场的兵种大狂欢活动中限时开放。</TimelineRow>
    </TimelineItem>
</Timeline>

<p><small>数值核对于 2026-12-05。部落冲突维基提供<a href="https://clashofclans.fandom.com/wiki/Frost_Yeti?oldid=626989">冰霜大雪怪</a>和<a href="https://clashofclans.fandom.com/wiki/Frost_Yeti/Frostmite?oldid=626990">小冰怪</a>的属性与等级表。</small></p>

---
title: "部落冲突 coc 图腾投手升级数据"
navTitle: "图腾投手"
shownTitle: "图腾投手"
englishName: "Totem Thrower"
description: "图腾投手首次攻击和每投出 3 次巨石后的下一次攻击都会投出小图腾，小图腾落地后会击晕周围的防御建筑。"
module: upgrade-temp
imgFolder: temp_troops/0e1d
wiki: https://clashofclans.fandom.com/wiki/Totem_Thrower
canonical: /upgrade/0e1d-Totem-Thrower
dataSyncedOn: 2026-10-13
---

<script setup>
const tableExtraInfo0 = [];
const tableExtraInfo1 = [];
</script>

<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Totem_Thrower1.png" :imgAlt="$frontmatter.navTitle" :isSmallImg="true" />

<SmallTitle>重要说明</SmallTitle>

1. 图腾投手第一次攻击时投出小图腾，此后每投掷 3 次巨石，下一次攻击就会再投出一个小图腾。
2. 小图腾会击晕周围的防御建筑，并吸引火力。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="攻击偏好" pValue="无" />
    <UnitProperty pKey="攻击方式" pValue="单体 (仅地面)" />
    <UnitProperty pKey="占据人口" pValue="28" />
    <UnitProperty pKey="移动速度" pValue="2.75 格/秒" />
    <UnitProperty pKey="攻击间隔" pValue="2.5秒" />
    <UnitProperty pKey="射程" pValue="6格" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<UnitTable :tableExtraInfo="tableExtraInfo0">

| 等级 | 每秒伤害 | 每次伤害 | 生命值 | 小图腾等级 | 所需<br>大本等级 |
| --- | --- | --- | --- | --- | --- |
| 1 | 215 | 537.5 | 2000 | 1 | 1 |
| 2 | 216 | 540 | 2100 | 1 | 2 |
| 3 | 217 | 542.5 | 2200 | 1 | 3 |
| 4 | 218 | 545 | 2300 | 1 | 4 |
| 5 | 219 | 547.5 | 2400 | 1 | 5 |
| 6 | 250 | 625 | 2600 | 1 | 6 |
| 7 | 251 | 627.5 | 2700 | 1 | 7 |
| 8 | 252 | 630 | 2800 | 1 | 8 |
| 9 | 253 | 632.5 | 2900 | 1 | 9 |
| 10 | 295 | 737.5 | 3200 | 2 | 10 |
| 11 | 296 | 740 | 3300 | 2 | 11 |
| 12 | 297 | 742.5 | 3400 | 2 | 12 |
| 13 | 298 | 745 | 3500 | 2 | 13 |
| 14 | 330 | 825 | 3900 | 2 | 14 |
| 15 | 355 | 887.5 | 4200 | 3 | 15 |
| 16 | 395 | 987.5 | 4600 | 3 | 16 |
| 17 | 430 | 1075 | 5100 | 4 | 17 |
| 18 | 450 | 1125 | 5600 | 4 | 18 |
</UnitTable>

<SmallTitle>图腾属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="作用半径" pValue="5 格" />
    <UnitProperty pKey="每秒损失生命值" pValue="500" />
</UnitProperties>

<UnitTable :tableExtraInfo="tableExtraInfo1">

| 等级 | 图腾生命值 | 击晕时长 |
| --- | --- | --- |
| 1 | 3840 | 0.2秒 |
| 2 | 6720 | 0.3秒 |
| 3 | 9600 | 0.4秒 |
| 4 | 12400 | 0.5秒 |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/10/08">
        <TimelineRow>图腾投手在裂隙之乱活动中开放，活动截至10月25日。 <a href="https://supercell.com/en/games/clashofclans/blog/news/the-portal-panic-medal-event-rifts-its-way-into-clash/" target="_blank" rel="noopener noreferrer">来源</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/09/22">
        <TimelineRow>调整全部等级的伤害： 1级： 204 → 215 2级： 205 → 216 3级： 206 → 217 4级： 207 → 218 5级： 208 → 219 6级： 234 → 250 7级： 235 → 251 8级： 236 → 252 9级： 237 → 253 10级： 270 → 295 11级： 271 → 296 12级： 272 → 297 13级： 273 → 298 14级： 300 → 330 15级： 318 → 355 16级： 354 → 395 17级： 384 → 430 18级： 402 → 450 调整2至18级的生命值： 2级： 2,052 → 2,100 3级： 2,064 → 2,200 4级： 2,076 → 2,300 5级： 2,088 → 2,400 6级： 2,520 → 2,600 7级： 2,532 → 2,700 8级： 2,544 → 2,800 9级： 2,556 → 2,900 10级： 3,048 → 3,200 11级： 3,060 → 3,300 12级： 3,072 → 3,400 13级： 3,084 → 3,500 14级： 3,480 → 3,900 15级： 3,720 → 4,200 16级： 3,960 → 4,600 17级： 4,380 → 5,100 18级： 4,680 → 5,600 调整1级的生命值：2,040→2,000。调整全部等级的迷你图腾 眩晕时间： 1级： 0.1秒 → 0.2秒 2级： 0.1秒 → 0.3秒 3级： 0.2秒 → 0.4秒 4级： 0.2秒 → 0.5秒</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/08/31">
        <TimelineRow>图腾投手已加入游戏文件，共18级。</TimelineRow>
    </TimelineItem>
</Timeline>


<p><small>数值核对：2026-10-13 · <a href="https://clashofclans.fandom.com/wiki/Totem_Thrower?oldid=625663" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

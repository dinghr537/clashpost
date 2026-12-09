---
title: "部落冲突 coc 铁匠铺升级数据"
navTitle: "铁匠铺"
shownTitle: "铁匠铺"
description: "把合适的魔法矿石带到这来，升级英雄的装备，让他们变得更加强大！熔炉冒出的烟可用于熏制美味的牛腩，虽然这并不健康。"
module: upgrade-home
imgFolder: home_buildings/0488
wiki: https://clashofclans.fandom.com/wiki/Blacksmith
canonical: /upgrade/0488-Blacksmith
dataSyncedOn: 2026-12-08
dataVersionUpdatedOn: 2026-12-08
---

<UnitInfo :folder="$frontmatter.imgFolder" imgSrc="Blacksmith11.png" :imgAlt="$frontmatter.navTitle" :description="$frontmatter.description" :isSmallImg="true" />

<SmallTitle>各等级图片</SmallTitle>

<Panel>
    <UnitImgGroup :folder="$frontmatter.imgFolder">
        <UnitImg imgTitle="1 - 2 级" imgSrc="Blacksmith1.png" />
        <UnitImg imgTitle="3 - 4 级" imgSrc="Blacksmith3.png" />
        <UnitImg imgTitle="5 - 6 级" imgSrc="Blacksmith5.png" />
        <UnitImg imgTitle="7 - 8 级" imgSrc="Blacksmith7.png" />
        <UnitImg imgTitle="9 级" imgSrc="Blacksmith9.png" />
        <UnitImg imgTitle="10 级" imgSrc="Blacksmith10.png" />
        <UnitImg imgTitle="11 级" imgSrc="Blacksmith11.png" />
    </UnitImgGroup>
</Panel>

<SmallTitle>建筑数量对照表</SmallTitle>

<BuildingNum>
    <BuildingNumRow title="大本等级" num="1 - 7, 8 - 19" />
    <BuildingNumRow title="建筑数量" num="    0,      1" />
</BuildingNum>

<SmallTitle>重要说明</SmallTitle>

1. 升级铁匠铺可以使英雄装备升级到更高的等级，并解锁新的装备，同时也可以增加矿石的最大储量。
2. 所谓的矿石指闪亮矿石（蓝矿）、璀璨矿石（紫矿）、星辉矿石（黄矿）这三种资源，这三种资源只在升级装备时使用，其中蓝矿最常见，黄矿最稀缺。
3. 英雄装备可以赋予英雄一定的技能，详情请前往对应的装备页面查看。
4. 升级装备不需要时间，只需花费矿石。
5. 升级装备不占用 [建筑工人](/upgrade/0500-Builders-Hut)，也不占用 [实验室](/upgrade/0483-Laboratory)。
6. 铁匠铺会受到[雷电法术](/upgrade/0100-Lightning-Spell)等伤害法术的攻击，也不会被 [哥布林](/upgrade/0003-Goblin) 优先攻击。

<SmallTitle>属性</SmallTitle>

<UnitProperties>
    <UnitProperty pKey="占地面积" pValue="3×3" />
    <UnitProperty pKey="判定面积" pValue="2×2" :isJudgeSquare="true" />
</UnitProperties>

<SmallTitle>升级数据</SmallTitle>

<script setup>
const tableExtraInfo = [
    {
        "column": 2,
        "type": "number",
        "icon": "Shiny_Ore",
        "noGoldPass": true
    },
    {
        "column": 3,
        "type": "number",
        "icon": "Glowy_Ore",
        "noGoldPass": true
    },
    {
        "column": 4,
        "type": "number",
        "icon": "Starry_Ore",
        "noGoldPass": true
    },
    {
        "column": 5,
        "type": "cost",
        "gpClass": "building",
        "icon": "Elixir"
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

<UnitTable :tableExtraInfo="tableExtraInfo">

| 等级 |  生命值 |蓝矿的<br>最大储量|紫矿的<br>最大储量|黄矿的<br>最大储量|  升级费用 | 升级时间 |升级后可<br>获得的经验|所需<br>大本等级| 解锁的装备 |
| ---- |   ---- |        ---      |        ---      |       ---      |    ---   |   ---   |         ---         |      ---      |    ---    |
| 1 | 700 | 10000 | 1000 | 200 | 600000 | 0,12,0,0 |  | 8 | <a href="/upgrade/0702-Earthquake-Boots">地震金靴</a> |
| 2 | 800 | 15000 | 1500 | 300 | 1200000 | 1,0,0,0 |  | 9 | <a href="/upgrade/0742-Giant-Arrow">巨型箭矢</a> |
| 3 | 900 | 20000 | 2000 | 400 | 2300000 | 2,0,0,0 |  | 10 | <a href="/upgrade/0703-Vampstache">嗜血胡须</a><br><a href="/upgrade/0722-Metal-Pants">铁甲短裤</a> |
| 4 | 1000 | 25000 | 2500 | 500 | 3000000 | 3,0,0,0 |  | 11 | <a href="/upgrade/0782-Rage-Gem">狂暴宝石</a> |
| 5 | 1100 | 30000 | 3000 | 600 | 5000000 | 4,0,0,0 |  | 12 | <a href="/upgrade/0743-Healer-Puppet">天使木偶</a><br><a href="/upgrade/0723-Noble-Iron">贵族哑铃</a> |
| 6 | 1200 | 35000 | 3500 | 700 | 6200000 | 4,12,0,0 |  | 13 | <a href="/upgrade/0783-Healing-Tome">治疗书卷</a> |
| 7 | 1300 | 40000 | 4000 | 800 | 9200000 | 5,0,0,0 |  | 14 | <a href="/upgrade/07c2-Hog-Rider-Puppet">野猪骑士木偶</a> |
| 8 | 1400 | 45000 | 4500 | 900 | 10000000 | 6,0,0,0 |  | 15 | <a href="/upgrade/07c3-Haste-Vial">急速药水瓶</a> |
| 9 | 1500 | 50000 | 5000 | 1000 | 11000000 | 7,0,0,0 |  | 16 | [爆震器](/upgrade/07e2-Stun-Blaster) |
| 10 | 1600 | 50000 | 5000 | 1000 | 17000000 | 10,0,0,0 |  | 17 | [雷电獠牙](/upgrade/07e4-Electro-Fangs) |
| 11 | 1700 | 50000 | 5000 | 1000 | 31000000 | 15,12,0,0 |  | 18 | \ |
</UnitTable>

<SmallTitle>英雄装备等级上限</SmallTitle>

18 本可将铁匠铺升到 11 级，把已获得的传奇装备从 30 级继续升到 33 级。首件传奇装备[暴雪战斧](/upgrade/0708-Blizzard-Axe)通过铸造活动获取。[官方装备说明](https://supercell.com/en/games/clashofclans/zh-hans/blog/news/an-all-new-equipment-rarity-is-coming-to-clash-of-clans/)

<UnitTable>

| 铁匠铺等级 | 普通装备上限 | 史诗装备上限 | 传奇装备上限 |
| --- | --- | --- | --- |
| 1 | 9 | 12 | 15 |
| 2 | 9 | 12 | 15 |
| 3 | 12 | 15 | 18 |
| 4 | 12 | 15 | 18 |
| 5 | 15 | 18 | 21 |
| 6 | 15 | 18 | 21 |
| 7 | 18 | 21 | 24 |
| 8 | 18 | 24 | 27 |
| 9 | 18 | 27 | 30 |
| 10 | 18 | 27 | 30 |
| 11 | 18 | 27 | 33 |
</UnitTable>

<SmallTitle>更新历史</SmallTitle>

<Timeline>
    <TimelineItem date="2026/12/08">
        <TimelineRow>新增 11 级铁匠铺，18 本可升，传奇装备等级上限提高至 33 级。 <a href="https://clashofclans.fandom.com/wiki/Blacksmith?oldid=627045" target="_blank" rel="noopener noreferrer">维基记录</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/11/16">
        <TimelineRow>铁匠铺可被伤害法术击中。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2026/04/27">
        <TimelineRow>新增 10 级铁匠铺。 <a href="https://supercell.com/en/games/clashofclans/blog/release-notes/the-sound-of-clash-update/" target="_blank" rel="noopener noreferrer">官方公告</a></TimelineRow>
    </TimelineItem>
    <TimelineItem date="2025/10/06">
        <TimelineRow>6 ~ 9 级铁匠铺的升级时间减少。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2025/03/24">
        <TimelineRow>1 ~ 6、8 ~ 9 级铁匠铺的升级时间减少。</TimelineRow>
        <TimelineRow>1 ~ 2、5 ~ 9 级铁匠铺的升级费用降低。</TimelineRow>
        <TimelineRow>5 级铁匠铺可以再解锁一个装备：贵族哑铃。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2025/02/10">
        <TimelineRow>3 级铁匠铺可以再解锁一个装备：铁甲短裤。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2024/11/25">
        <TimelineRow>8 级铁匠铺的升级费用降低。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2024/02/27">
        <TimelineRow>铁匠铺改为使用圣水升级。</TimelineRow>
        <TimelineRow>现在 7 ~ 8 级铁匠铺可以解锁新装备了。</TimelineRow>
    </TimelineItem>
    <TimelineItem date="2023/12/12">
        <TimelineRow>16 本推出，新建筑：铁匠铺，共设 9 个等级。其中前 6 个等级可解锁新装备，后 3 个等级不解锁任何装备。</TimelineRow>
    </TimelineItem>
    <TimelineItem :historyBottom="true" />
</Timeline>
<p><small>数值核对：2026-12-08 · <a href="https://clashofclans.fandom.com/wiki/Blacksmith?oldid=627045" target="_blank" rel="noopener noreferrer">部落冲突维基</a>。</small></p>

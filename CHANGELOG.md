# Changelog

## [0.1.12]

### English

Restored all five sage trade levels on 26.1.2. Locate any ruin in the current dimension with `/locate structure #immortalstorage:ruins`. Only some ruins have a sage.

### 简体中文

修复 26.1.2 仙师孑遗缺少交易的问题。1.21.1 沿用原有事件交易。八种遗址保留原 ID、生成间距与权重。定位遗址不保证其中有仙师。

| 维度 / Dimension | 分类 / Tag | 结构 ID / IDs (immortalstorage:) |
| --- | --- | --- |
| 主世界 / Overworld | #immortalstorage:ruins_sect | cloud_sect, drifting_sect, buried_sect |
| 主世界 / Overworld | #immortalstorage:ruins_watch | broken_watch |
| 下界 / Nether | #immortalstorage:ruins_court | cinder_court, buried_court |
| 下界 / Nether | #immortalstorage:ruins_beast | ashen_beast |
| 末地 / End | #immortalstorage:ruins_end | last_watch |

指定单体使用 `/locate structure immortalstorage:cloud_sect`，按类别使用 `/locate structure #immortalstorage:ruins_sect`。

## [0.1.11]

### English

- Domain Expansion carries creatures and loose items between the realm and the outside world. Players stay in place.
- Explore eight ruin layouts across three dimensions. Discover the vanished immortals’ notes, brush sand at the broken pavilion and gravel by the fossil, and meet surviving sages in new robes.
- Ruin chests roll at most one pill. Ancient Jade can appear in sects and pavilions. The Treasure Basin now matches all five ruin tables to their home dimensions.
- Village and fortress supplies are smaller. End cities no longer grant a direct leap to stage six by default.
- Personal realms gain clearer boundary markers and a visual pulse as tribulations expand the realm.

### 简体中文

- 领域展开和收回时，按当前位置转移范围内的生物和掉落物。玩家留在原维度。
- 新区块会生成八种遗址布局。寻找十二段离界残页，在折云亭刷沙、在魔兽遗骸刷沙砾，拜访身披新袍的仙师孑遗。
- 遗址每箱最多一颗丹药。仙门与两座仙亭有机会获得古玉，聚宝盆按维度采集五组遗址奖励。
- 调低村庄、下界要塞和末地城的丹药供给，末地城默认不再掉落可直升六阶的飞升丹。
- 仙窍增加边界标记与渡劫扩张特效。

## [0.1.10]

### English

- From stage six, use the vanilla Pick Block binding to move matching Xianqiao stock straight into your main hand. The previous stack goes to your inventory first and any remainder goes back to Xianqiao. Item components are preserved and creative picking is unchanged.
- Reworked container and machine screens to fit smaller windows. Expanded sidebars now align from row to row, redundant headings and blank space are removed, and real inventory slots stay usable.
- Added reloadable machine allowlists and blocklists by tier and mode for the World Shard Miner, Simulated Spirit Field, and Simulated Reincarnation Furnace. Machines keep their existing behavior if no list is configured.
- Completed English and Simplified Chinese machine labels and tooltips, restored missing status text on 26.1.2, and improved placement of optional inventory-sorting controls on supported screens.

- **Known limitations:** On 1.21.1 with Create 6.0.10, targeting a schematic entity in survival does not retrieve its schematic from Xianqiao. On either version, switching hotbar slots and picking in the same game tick can put the item in the previous slot. Switch slots first, then pick.

### 简体中文

- 六阶起可用原版选取键，把仙窍中的匹配物品直接移到主手。旧手持优先移入背包，放不下的部分回到仙窍；保留物品组件，创造模式选取不变。
- 调整容器和机器界面以适应窄窗。展开侧栏各行左右对齐，去除重复标题和多余留白，保留真实物品槽的可用性。
- 世界碎片采集器、模拟灵田和模拟轮回炼化炉新增按等级及模式生效、可重载的黑白名单；未配置名单时保持原有行为。
- 补全机器界面的中英文标签及提示，恢复 26.1.2 缺失的状态文字，并改善受支持界面中可选物品整理控件的位置。
- **已知限制：** 1.21.1 生存模式下，瞄准 Create 6.0.10 的蓝图实体时，选取键不能从仙窍取出蓝图。两版若在同一游戏刻切槽并选取，物品可能进入原快捷栏槽位；可先切槽，再选取。

## [0.1.9]

### English

- From stage six, Pick Block moves matching Xianqiao stock into your main hand. The previous stack goes to your inventory first, then Xianqiao; item components and Yuan accounting are preserved. Creative picking stays unchanged.

- Completed machine page localization, including face labels, ruin states, mode titles and full-title tooltips. Restored missing status labels on 26.1.2 and supplied optional Nemo filter translations.

- Added the non-stackable Guixu Time-Shift Staff, crafted from Immortal Forged Alloy, Nurturing Crystal, two sticks and a Miniature Immortal Ruin; it has no durability.
- Right-click applies permanent 2x/4x/8x/16x/32x acceleration with cyan borders and face labels. Sneak-scroll selects the next tier; Shift-right-click clears acceleration.
- A second right-click spends one Primordial Qi for a red 1024x boost lasting 60 real-time seconds, then restores the original permanent tier.
- Staff acceleration multiplies with realm acceleration, respects acceleration blacklist tags, and optionally accelerates random ticks. Ancient Jade explains it in both languages.
- Xianqiao managers and disks join AE2/RS networks. A disk drive can provide exchange recipes without a manager; removing the disk withdraws them.
- Connected paid sources provide item/fluid processing patterns without requiring a filled cache. Free sources remain real terminal stock; paid stock projections remain on the Xianqiao interface.
- Each crafting delivery settles the full supplied batch; the connected network controls when deliveries occur. Manager breaking follows its owner permissions.
- Added reloadable level/mode blacklists and whitelists for the World Shard Miner, Simulated Spirit Field and Simulated Reincarnation Furnace, plus addon APIs. Unconfigured machines retain their existing behavior.
- Machine configuration windows share face controls and output switches, with compact native title rows and no duplicate headings. Nemo’s Inventory Sorting filters stay above the title without covering machine controls.

### 简体中文

- 六阶起可用原版选取键将仙窍中的匹配物品移到主手，旧手持优先放入背包、余量回仙窍；保留物品组件并遵循真元／仙元账目，创造模式选取保持原样。

- 补全机器各页中英文方向、仙墟状态、模式标题与完整标题提示；修复 26.1.2 状态文字缺失，并补充可选 Nemo 筛选框翻译。

- 新增归墟时移法杖：仙锻合金、蕴灵晶、两根木棍和迷你仙墟合成，无耐久、不可堆叠。
- 右键赋予常驻 2x/4x/8x/16x/32x 加速，显示青色边框与六面倍率；潜行滚轮选择下一档，Shift 右键清除加速。
- 再次右键消耗一个混元一气，获得红色 1024x 加速，持续真实时间 60 秒后恢复原常驻档位。
- 时移与仙窍加速相乘，遵守加速黑名单标签，并可配置随机刻加速；古玉提供双语说明。
- 仙窍管理器与磁盘接入 AE2/RS。驱动器内的磁盘可独立提供兑换配方，取出磁盘后撤回配方。
- 已连接的付费源脉提供物品和流体处理样板，无须预先填满缓存；免费源脉显示为终端库存，付费库存投影保留在仙窍接口。
- 每次合成投递按实际交付材料全量结算，投递节奏由所接网络决定；管理器拆除遵循拥有者权限。
- 世界碎片采集器、模拟灵田、模拟轮回炼化炉新增按等级与模式生效的可重载黑白名单及附属 API；未配置时保持既有行为。
- 机器配置窗口统一六面按钮与输出开关的呈现，复用原生标题行、去除额外占位留白；Nemo’s Inventory Sorting 的筛选框与图钉放在标题上方，避让机器控件。

## [0.1.8]

### English

- The crafting table can awaken a Nurturing Crystal Bedrock again: eight Immortal Yuan around one inactive bedrock produce the active block in a single shaped recipe. The compressor keeps its identical batch recipe, so both stations bill the same materials for the same result.
- With AE2 installed, one Certus Quartz Block and eight Immortal Yuan compress into one Flawless Budding Certus Quartz, a budding block that never decays while its buds grow. The recipe is gated on AE2, so an installation without it never loads that recipe and neither the compressor nor the recipe viewers list it.
- Ancient Jade documents both activation routes in English and Simplified Chinese, and its AE2 page appears only when AE2 is installed.

### 简体中文

- 合成台重新可以激活蕴灵晶母岩：八枚仙元环绕一块失活的母岩，一次有序合成即得激活后的方块。压缩机保留同一整批配方，两个工作站的材料与产物完全一致。
- 安装 AE2 后，一块赛特斯石英块与八枚仙元可在锻灵压缩机中压出一块无瑕赛特斯石英母岩，它培育晶芽时不会受损。该配方以 AE2 为加载条件，未安装时整条配方不存在，压机与配方查看器都不会列出它。
- 古玉手册以中英双语记录两条激活路线，其中 AE2 页面仅在安装 AE2 时出现。

## [0.1.7]

### English

- Added the Enchantment Compressor and the Enchantment Decompressor: build the Spirit Forging multiblock with an Enchanting Table above the core instead of a Treasure Basin, and the same shell runs the enchantment pair, with the core's polarity still switching compressor and decompressor.
- Both machines reuse the spirit machines' interface: the same slot layout and arrow, the six-face mode panel moving up to 64 items per tick, the same three-state redstone control, direct Xianqiao output and the same chain particles, now tinted in experience-rune green.
- Unlike the spirit machines, the enchantment machines deduct their materials only when the product is taken out. Tearing the structure down, reversing the core, swapping the top block or breaking the block instead discards the uncollected product, so nothing drops, while the materials stay in the machine and drop with it.
- The Enchantment Compressor treats books, enchanted ones and plain ones alike, as materials only. Books alone merge into a single enchanted book; with an item present, every enchantment moves onto the first non-book item and the remaining items are disenchanted where they stand. Enchantment conflicts are ignored and a repeated enchantment keeps its highest level.
- The Enchantment Decompressor splits one composite enchanted book or enchanted item into single-enchantment books: up to eleven in a fixed order, with any leftover enchantments staying on the carrier. An item is always handed back, while a book carrier is spent and never returned as a plain book.
- The Ancient Jade handbook documents the structure, the slot behaviour, the merge and split rules and the deferred material cost in English and Simplified Chinese.
- A product that has not been taken yet now follows the material slots: placing or removing material refreshes the output immediately, so the machine always shows what its current contents make, and a take still pays the cost once for the product it came from.
- Fixed a duplication where taking a product with shift-click left a second copy inside the machine.
- The Spirit Instrument, the Immortal Artifact and the three spirit swords are ordinary enchantable items now: the enchantment compressor accepts them as carriers, and enchanting tables, anvils and other mods recognise them the same way they recognise the netherite tool and sword lines they follow.
- Spirit Repair is a standard enchanting-table offer now: thirty levels with fifteen bookshelves can offer it on anything durability-based, including vanilla gear, while it keeps its other sources — granted on the equipment the first time it is made, librarian trades and loot. The handbook documents it in both languages.

### 简体中文

- 新增附魔压缩机与附魔解压器：把锻灵多方块上层的聚宝盆替换为附魔台，同一外壳即运行附魔机；核心极性依旧切换压缩机与解压器。
- 两台机器沿用锻灵机的界面：槽位排布与箭头一致，六面面板每 tick 吞吐 64 件，红石三态控件、仙窍直出与铁链粒子相同，粒子改为经验符文绿。
- 与锻灵机不同，附魔机只在产物被取出时才扣材料。拆除结构、反转核心、更换顶层方块或破坏方块则直接作废未取走的产物（什么都不掉落），材料仍留在机器内并随方块一同掉落。
- 附魔压缩机把书（附魔书与普通书）一律当作材料。只有书时整合为一本附魔书；存在物品时，全部附魔转移到序号最小的非书物品上，其余物品在原地被清除附魔。合并无视附魔冲突，同名附魔取最高等级。
- 附魔解压器把一本复合附魔书或一件附魔物品拆成单附魔书：按固定顺序最多拆出十一本，未拆完的附魔留在载体上。物品载体始终返还，书作为载体则被消耗，不会返还普通书。
- 古玉指导书以中英双语记录结构、槽位行为、合并与拆分规则以及延迟扣料。
- 未取走的产物现在跟随材料槽：放入或取出材料都会立刻刷新产物槽，机器始终显示当前材料能做出的结果；取走时仍按这份产物只扣一次材料。
- 修复使用 Shift 点击取走产物时会复制出一份产物的缺陷。
- 灵器、仙器与三把灵剑现在是普通的可附魔物品：附魔压缩机可以把它们作为载体放入，附魔台、铁砧与其他模组也按它们所对应的下界工具与剑线来识别。
- 灵气修复成为标准的附魔台附魔：30 级、15 个书架即可把它提供在任何以耐久为基础的物品上（含原版装备），同时保留原有的其它获取方式——装备首次制成时自带、图书管理员交易与战利品。古玉手册以中英双语记录它。

## [0.1.6]

### English

- Fixed the Spiritual Aura Guard virtual elytra conflicting with creative and realm flight: ability flight now ends a gliding state before the player moves, and the elytra can neither deploy nor boost while flying.
- Added the Spirit Forging multiblock around a Miniature Immortal Ruin. Eight World Barrier blocks and twelve iron chains ring the core, a World Shard Miner sits below and a Treasure Basin above; forming it opens a 4x3 input to a single output, and reversing the core switches the same structure between two machines.
- The Spirit Forging Compressor converts source resources into Immortal Yuan in whole batches and accepts datapack compression recipes; the Spirit Decompressor turns one input into up to twelve outputs with atomic multiple results. Both share the simulated-machine face panel, six-face transfer at 64 items per tick, direct Xianqiao output and three-state redstone control, and switching core polarity ejects their caches.
- Ancient Jade documents the structure with a full projection and layer diagrams, and JEI and EMI list the compression and decompression production categories, so the multiblock can be built and used straight from the handbook.
- New recipes: quartz slabs return 2 quartz while blocks, stairs and chiseled variants return 4; an amethyst block returns 4 amethyst shards; ores split into their stone and their drops, so coal ore gives cobblestone and 4 coal; and one amethyst block or inactive Nurturing Crystal Bedrock plus eight ImmortalPower activates its budding or active form. Compression accepts counted multiple materials, including overlapping tag ingredients, and consumes nothing when the output is blocked.
- Added the missing Source Vein Manager and Xianqiao Redstone Interface crafting recipes with matching handbook pages, and hollow-frame blocks no longer hide neighbouring block faces.
- Stages 6 and above gain constant Night Vision that renews before vanilla expiry and never shortens a stronger, longer or infinite external effect.
- The Spirit Instrument and Immortal Artifact now locate resources: yellow outlines mark containers and loot, purple marks spawners and green marks archaeology, while a held Mine-mode artifact adds white ore outlines. Ore outlines follow a loot dictionary built from real loot tables at world load, so an off-hand drop or ore selects every variant of its source family.
- Item and block rendering: non-source block items reuse their placed model, block state and world renderer in the inventory and in hand, and the Miniature Immortal Ruin draws opaquely with a depth-writing shell over a black-and-white polarity texture.
- Realm time acceleration now guards repeated entity calls, honours acceleration-exclusion tags and isolates extra-tick failures; the obsolete time-flow keybinding was removed, and handbook layer order, preview centring and culling were corrected.
- Updated the bilingual Ancient Jade handbook and localization text for every change above.

### 简体中文

- 修复灵气护体虚拟鞘翅与创造飞行、仙窍飞行的冲突：主动飞行时在移动前结束虚拟滑翔，飞行中既不能展开也不能加速鞘翅。
- 新增以迷你仙墟为核心的锻灵多方块：八块世界胎壁与十二条铁链环绕核心，下方为世界碎片开采器、上方为聚宝盆；成型后打开 4x3 输入到单输出的界面，反转核心即可在同一结构上切换两台机器。
- 锻灵压缩机按整批把源资源兑换为仙元，支持数据包压缩配方；锻灵解压器把单输入拆为最多十二输出，多结果原子化提交。两者共用模拟机器六面面板、每 tick 64 件六面传输、仙窍直出与三态红石控件，切换核心极性会弹出各自缓存。
- 古玉指导书提供完整结构投影与逐层分解，JEI 与 EMI 列出压缩与解压两类生产配方，照着手册即可搭建并使用。
- 新增配方：石英半砖拆解为 2 个石英，整块、楼梯与凿刻变体为 4 个；一块紫水晶块拆解为 4 枚紫水晶碎片；原矿拆为石料与掉落物，例如煤矿石产出圆石与 4 个煤炭；一块紫水晶块或失活的蕴灵晶母岩加八枚仙元可激活为紫水晶芽床或蕴灵晶母岩。压缩支持计数多材料与重叠标签原料，输出被阻挡时不消耗材料。
- 补全缺失的源方块管理器与仙窍红石接口合成配方，并加入对应指导书页面；中空框架不再隐藏相邻方块表面。
- 六阶及以上新增常驻夜视：在原版到期前续期，且不会缩短来自其他来源的更强、更长或无限时长的效果。
- 灵器与仙器新增资源定位：黄色框标记容器与战利品、紫色框标记刷怪笼、绿色框标记考古，手持挖掘模式仙器再加白色矿物框。矿物定位依据世界载入时由真实掉落表建立的词典，副手掉落物或原矿会选中同一来源族的全部变体。
- 重做物品与方块渲染：非源方块物品在物品栏与手持时复用放置后的模型、方块状态与世界渲染器；迷你仙墟改为不透明绘制，以黑白极性纹理保持外壳深度写入。
- 仙窍时间加速保护重复实体调用、遵守加速排除标签，并隔离额外 tick 的失败；移除废弃的时间流速快捷键，并修正指导书层序、预览居中和遮挡剔除。
- 同步更新中英双语古玉指导书与本地化文本。

## [0.1.5]

### English

- Added stage-8 Soul Escape: the rebindable Soul Escape key (F7 by default) toggles spectator mode, and leaving restores the exact game mode you had before.
- Soul Escape needs neither cheats nor operator permissions, so it also works in hardcore and cheat-free worlds. A spectator state produced by another command is never treated as Soul Escape.
- Added warp travel to the Immortal Artifact's teleport mode: with ImmortalPower in the off hand, each item warps 100 blocks along the horizontal look direction, the whole off-hand stack is consumed, and the landing is the highest safe spot in the target column.
- A warp without a safe landing is cancelled and spends nothing, and a near-vertical look direction does not warp.
- Warp travel prepares its landing area before moving you, so the destination chunks are already loaded on arrival; the ordinary teleport stays a fast short hop and reports the distance covered.
- Fixed the Immortal Artifact's mode textures on the newer Minecraft line: the artifact now switches its mode sprite and its adaptive mining-tool sprite like the Spirit Instrument.
- The Spiritual Aura Guard virtual elytra now follows the vanilla elytra rules: it only deploys while you are not flying, and the second press of a flight double-tap always toggles flight instead of folding the glide.
- The Ancient Jade handbook documents Soul Escape, warp travel and the flight precedence in English and Simplified Chinese.

### 简体中文

- 八阶新增灵魂出窍：默认 F7（可自定义）进入与退出旁观者模式，退出时恢复进入前的游戏模式。
- 灵魂出窍不依赖作弊开关与操作员权限，极限模式与未开启作弊的世界同样可用；由其他命令产生的旁观者状态不会被当成灵魂出窍。
- 仙器传送模式新增折跃传送：副手持有仙元时，每枚仙元沿视线水平方向折跃 100 格，一次性消耗整叠副手仙元，落点取目标列最高的安全位置。
- 找不到安全落点时折跃取消且不消耗仙元；视线接近垂直时不会折跃。
- 折跃会先准备好落点区域再移动玩家，抵达时落点区块已经加载；普通传送保持轻量的短距跃迁，并提示本次传送距离。
- 修复新一代 Minecraft 中仙器的模式贴图：仙器的模式贴图与自适应挖掘工具贴图现在会像灵器一样切换。
- 灵气护体虚拟鞘翅改为按原版鞘翅规则工作：仅在未处于飞行时展开，双击切换飞行的第二次按键交还飞行，不再被鞘翅占用。
- 古玉手册以中英双语补充灵魂出窍、折跃传送与飞行优先级的说明页。

## [0.1.4]

### English

- Changed the Spiritual Aura Guard virtual elytra boost from Ctrl+Z to double-tapping the forward key (W by default).
- Boost follows keyboard rebinding of the forward control. Each boost requires two presses within 350 ms; holding the key does not repeat it.
- Pending taps are cleared when virtual flight ends, a menu opens, the game pauses, or the window loses focus.
- Updated the bilingual Ancient Jade handbook with virtual elytra flight and boost controls.
- Rewrote the README as a concise bilingual overview of all items and the main progression.

### 简体中文

- 将灵气护体虚拟鞘翅的加速操作由 Ctrl+Z 改为双击前进键（默认 W）。
- 加速操作跟随前进键的键盘重绑定。每次加速需在 350 毫秒内按下两次，长按不会重复触发。
- 结束虚拟飞行、打开界面、暂停游戏或窗口失焦时，清除尚未完成的双击输入。
- 更新中英双语古玉手册，补充虚拟鞘翅的飞行与加速操作说明。
- 将 README 重写为简要的双语全物品与主要流程简介。

## [0.1.3]

### English

- Added machine-category tags and a shared `immortalstorage:machines` tag.
- Added three-state redstone control to ImmortalStorage machines, combined with existing machine switches using AND logic.
- Added the Xianqiao Redstone Interface with normal/inverted Schmitt-trigger monitoring, full redstone output, and active-state lighting.
- Added its compact two-row configuration UI, persistent thresholds, external-resource selection, player inventory, and expanded bilingual handbook instructions.
- Fixed its Blockbench-derived block, texture, state, inventory, and held-item models.
- Restored the intended Miniature Immortal Ruin projected silhouette and corrected redstone-control placement on affected settings screens.
- Maintained separate builds for both supported Minecraft/NeoForge generations.

### 简体中文

- 新增机器分类标签及统一管理用的 `immortalstorage:machines` 标签。
- 为仙藏机器新增三态红石控制，并与机器原有开关执行 AND 逻辑。
- 新增仙窍红石接口，支持正相/反相施密特触发、满强度红石输出和激活照明。
- 新增紧凑两行配置界面、持久化阈值、额外资源选择、玩家背包及扩写后的双语手册说明。
- 修复按 Blockbench 设计导出的方块、材质、状态、物品栏与手持模型。
- 恢复迷你仙墟应有的投影轮廓，并修正相关设置页的红石控件位置。
- 为两个受支持的 Minecraft/NeoForge 世代分别维护独立构建。

## [0.1.2]

### English

- Added the Immortal Art Remains and Immortal-Forged material progression chain.
- Added the Immortal One's Rule, Spiritual Aura Guard, virtual elytra flight, and the five-mode Immortal Artifact.
- Added the Information Storage Crystal for copying and restoring supported machine configurations.
- Improved tool reach, building, mining, teleportation, exploration, and cultivation equipment behavior.
- Fixed Create nurturing registration, embedded crafting and stonecutting continuity, recipe transfer, storage clicks, and several rendering issues.
- Expanded advancements and the bilingual Ancient Jade handbook.
- Added and stabilized the second supported Minecraft/NeoForge generation.

### 简体中文

- 新增仙法遗骸与仙锻材料进阶链。
- 新增仙师度、灵气护体、虚拟鞘翅飞行及五模式仙器。
- 新增信息存储水晶，可复制并恢复受支持机器的配置。
- 强化工具触及、建筑、挖掘、传送、探索与修仙装备行为。
- 修复机械动力蕴灵注册、内置合成与切石连续操作、配方转移、存储点击及多项渲染问题。
- 扩充成就与中英双语古玉手册。
- 新增并稳定维护第二个 Minecraft/NeoForge 支持世代。

## [0.1.1]

### English

- Published separate builds for both supported game generations.
- Restored the embedded stonecutter layout and recipe display.
- Fixed recipe selection and result continuity after taking crafted outputs.
- Improved compatibility behavior for migrated interfaces and interactions.

### 简体中文

- 为两个受支持的游戏世代分别提供独立构建。
- 恢复内置切石机的界面布局与配方显示。
- 修复取出产物后的配方选择与连续合成。
- 改进迁移界面与交互的兼容行为。

## [0.1.0]

### English

- Completed the core cultivation progression, personal Xianqiao realm, storage, energy, machine, equipment, pill, and Miniature Immortal Ruin systems.
- Added the World Barrier system for protecting personal-realm boundaries.
- Expanded automation through interfaces, managers, source veins, simulated machines, and stabilized ruin variants.
- Added broad optional integration with storage, recipe-viewer, technology, magic, and building mods.
- Completed bilingual interfaces, configuration text, advancements, and Ancient Jade documentation.

### 简体中文

- 完成修仙进阶、个人仙窍、存储、能量、机器、装备、丹药与迷你仙墟等核心系统。
- 新增用于保护个人仙窍边界的世界胎壁系统。
- 通过接口、管理器、源方块、模拟机器和稳定化仙墟系列扩展自动化能力。
- 广泛支持存储、配方查看、科技、魔法与建筑类可选模组联动。
- 完成双语界面、配置文本、成就与古玉手册说明。

## [0.0.12]

### English

- Added reinforcement plugins for supported machines with multiple processing-speed tiers.
- Added dynamic AE2 and Refined Storage support for registered addon resource types.
- Improved Immortal Furnace plugin handling, interface storage bridges, and source-resource behavior.
- Added the second supported game-generation implementation while preserving the original generation's behavior.
- Fixed multiple UI, rendering, storage, and compatibility issues across both generations.

### 简体中文

- 为受支持机器新增多档处理速度强化插件。
- 新增 AE2 与精致存储对附属注册资源类型的动态支持。
- 改进仙炉插件、接口存储桥与源资源行为。
- 在保持原世代行为的同时新增第二个受支持游戏世代实现。
- 修复两代中的多项界面、渲染、存储与兼容问题。

## [0.0.11]

### English

- Added FE, Mana, and Source Immortal Energy Crystals with Xianqiao storage interaction.
- Added long-valued external-resource storage and improved AE2/Refined Storage integration.
- Added new source blocks, simulated machines, and Miniature Immortal Ruin variants.
- Improved source-block rendering, interface transfer behavior, and bilingual handbook coverage.
- Fixed storage synchronization, capability, model, and compatibility issues.

### 简体中文

- 新增电力、魔力与魔源仙能水晶，并接入仙窍存储交互。
- 新增长整型额外资源存储并改进 AE2/精致存储联动。
- 新增源方块、模拟机器与迷你仙墟变体。
- 改进源方块渲染、接口传输行为与双语手册覆盖。
- 修复存储同步、能力、模型与兼容问题。

## [0.0.10]

### English

- Added Mekanism chemical-container interaction for Xianqiao storage.
- Improved sword tempering tooltips and percentage formatting.
- Reworked personal-realm time-flow controls into a clearer symmetric layout.
- Expanded bilingual Ancient Jade documentation.
- Fixed storage-addon compatibility, rendering, and configuration issues.

### 简体中文

- 新增仙窍存储与通用机械化学品容器的交互。
- 改进灵剑淬火提示与百分比格式。
- 将仙窍时间流速控件重排为更清晰的对称布局。
- 扩充中英双语古玉手册。
- 修复存储附属兼容、渲染与配置问题。

## [0.0.9]

### English

- Added persistent player identity and migration support for personal storage.
- Expanded AE2 and Refined Storage disk, key, and addon-resource integration.
- Added the Xianling Drive and strengthened owner-bound machine behavior.
- Improved external-resource icons and rendering in storage interfaces.
- Fixed storage duplication, missing-renderer, compatibility, and handbook-coverage issues.

### 简体中文

- 新增个人存储持久身份与迁移支持。
- 扩展 AE2 与精致存储磁盘、资源键和附属资源联动。
- 新增仙灵驱动器并强化机器认主行为。
- 改进存储界面的额外资源图标与渲染。
- 修复存储重复、缺失渲染器、兼容与手册覆盖问题。

## [0.0.8]

### English

- Added the Advanced Xianqiao Interface with configurable regional container automation.
- Added region preview, per-face interaction modes, scheduling options, and extended resource support.
- Updated Xianqiao Interface and sword models from their design sources.
- Improved bilingual controls and interface inheritance for advanced variants.
- Fixed preview synchronization and optional resource-capability registration.

### 简体中文

- 新增高级仙窍接口，支持可配置范围内的容器自动化。
- 新增范围预览、逐面交互、调度选项与扩展资源支持。
- 按设计稿更新仙窍接口与灵剑模型。
- 改进高级变体的双语控件与界面继承结构。
- 修复预览同步和可选资源能力注册。

## [0.0.7]

### English

- Added Echo Shard Source Veins and new entangled and advanced Miniature Immortal Ruin variants.
- Added independent normal/inverted scheduling, shared buffers, per-face interaction, and configurable collection/ejection behavior.
- Added Create fan-processing catalyst support for water and lava ruins.
- Improved ruin settings, previews, filtering, item decoration, and scheduler behavior.
- Expanded optional storage-addon resource mapping.

### 简体中文

- 新增回响碎片源方块及纠缠、高级迷你仙墟变体。
- 新增正反相独立调度、共享缓冲、逐面交互和可配置收集/投出行为。
- 为水仙墟与岩浆仙墟新增机械动力风扇处理触媒支持。
- 改进仙墟设置、预览、过滤、物品装饰与调度行为。
- 扩展可选存储附属资源映射。

## [0.0.6]

### English

- Added the Simulated Spirit Field with data-driven crops, replaceable substrates, growth animation, and automated harvesting.
- Added personal-realm day/night and weather controls.
- Added sided input/output, experience handling, automatic output, and personal-storage fuel payment for simulated machines.
- Improved simulated-machine models, interfaces, previews, and persistence.
- Fixed crop output, special-crop handling, and realm-state synchronization.

### 简体中文

- 新增模拟灵田，支持数据驱动作物、可替换基底、生长动画与自动收获。
- 新增个人仙窍日夜与天气控制。
- 为模拟机器新增分面输入输出、经验处理、自动输出及个人存储燃料支付。
- 改进模拟机器模型、界面、预览与持久化。
- 修复作物产出、特殊作物处理与仙窍状态同步。

## [0.0.5]

### English

- Added the advancement tree, One-Qi-Origin Sword, Spirit Capturer, and Simulated Reincarnation Furnace.
- Added staged beam attacks, creature capture/release, simulated loot processing, experience storage, and automatic output.
- Expanded tempering, ImmortalPower payment, personal-storage routing, and sided automation.
- Improved machine models, particles, previews, and recipe-viewer integration.
- Fixed interface transfer direction, animation resets, and several combat and storage edge cases.

### 简体中文

- 新增成就树、一气归元剑、拘灵器与模拟轮回炼化炉。
- 新增分阶段光束、生物收纳释放、模拟战利品处理、经验存储和自动输出。
- 扩展淬火、仙元支付、个人存储路由与分面自动化。
- 改进机器模型、粒子、预览与配方查看器联动。
- 修复接口传输方向、动画重置及多项战斗与存储边界问题。

## [0.0.4]

### English

- Added embedded smithing, a storage magnet toggle, exact-count tooltips, and improved search behavior.
- Added Ancient Jade archaeology loot, Qi Bottles, Primordial Qi, entity conversion, and teleport mode for the Spirit Instrument.
- Added stabilized-ruin filtering, linking, shared inventories, and one-way warp behavior.
- Expanded bilingual documentation, recipes, models, configuration, and compatibility.
- Fixed terminal interaction, external-resource handling, linking, rendering, and gameplay edge cases.

### 简体中文

- 新增内置锻造、存储磁铁开关、精确数量提示和改进后的搜索行为。
- 新增古玉考古战利品、采气瓶、混元一气、生物转化及灵器传送模式。
- 新增稳定化仙墟过滤、链接、共享容器与单向传送行为。
- 扩展双语说明、配方、模型、配置与兼容支持。
- 修复终端交互、额外资源、链接、渲染和玩法边界问题。

## [0.0.3]

### English

- Renamed the public product and namespace to ImmortalStorage.
- Bundled Patchouli and replaced the separate guide implementation with the bilingual Ancient Jade handbook.
- Added the Nurturing Crystal chain, Substitute Puppet, Miniature Immortal Ruin, Stabilized Miniature Immortal Ruin, and Immortal-Ruin-Forged Spirit Sword.
- Added personal-realm bed respawning, item rarity tiers, and shared inventory-decoration rendering.
- Improved terminal controls and fixed puppet bindings, ruin interaction, rendering, storage, and compatibility behavior.

### 简体中文

- 将公开产品名与命名空间统一更名为仙藏 ImmortalStorage。
- 内置帕秋莉，并以中英双语古玉手册替代独立指导界面。
- 新增蕴灵晶链、替死傀儡、迷你仙墟、稳定化迷你仙墟和仙墟锻灵剑。
- 新增个人仙窍床重生、物品稀有度与共享物品装饰渲染。
- 改进终端控件，并修复傀儡绑定、仙墟交互、渲染、存储与兼容行为。

## [0.0.2]

### English

- Added the special-operation key and persistent Spirit Sword recall reservations.
- Added unified Xianqiao storage for FE, chemicals, Mana, Source, Souls, and storage-addon resource keys.
- Added Building Gadgets and Create Schematicannon access to personal storage.
- Improved interface face controls, cache configuration, active automation, and passive capability access.
- Fixed external-resource transfers, Botania and Ars Nouveau behavior, source rendering, and compatibility issues.

### 简体中文

- 新增特殊操作键与可持久化的灵剑召回保留机制。
- 新增仙窍对电力、化学品、魔力、魔源、灵魂及存储附属资源键的统一存储。
- 新增建筑小帮手与机械动力蓝图大炮访问个人存储的能力。
- 改进接口逐面控制、缓存配置、主动自动化与被动能力访问。
- 修复额外资源传输、植物魔法、新生魔艺、源渲染及兼容问题。

## [0.0.1]

### English

- Added ten-stage cultivation progression and the bilingual Ancient Jade guide.
- Added per-player Kongqiao/Xianqiao storage and personal Xianqiao realms.
- Added TruePower, ImmortalPower, the Immortal Furnace, source systems, managers, and automation interfaces.
- Added the Spirit Instrument, Spirit Sword, World Shard Miner, Treasure Basin, tribulations, pills, ores, effects, and advancements.
- Added optional integration with major recipe-viewer, storage, technology, magic, and building mods.
- Added complete bilingual configuration and interface text.

### 简体中文

- 新增十阶段修仙进阶与中英双语古玉指导书。
- 新增每位玩家独立的空窍/仙窍存储与个人仙窍维度。
- 新增真元、仙元、仙炉、源系统、管理器与自动化接口。
- 新增灵器、灵剑、世界碎片采集器、聚宝盆、渡劫、丹药、矿物、效果与成就。
- 新增对主要配方查看、存储、科技、魔法与建筑类模组的可选联动。
- 新增完整中英双语配置与界面文本。
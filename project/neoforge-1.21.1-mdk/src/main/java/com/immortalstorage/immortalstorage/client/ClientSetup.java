package com.immortalstorage.immortalstorage.client;

import com.immortalstorage.immortalstorage.ImmortalStorageMod;
import com.immortalstorage.immortalstorage.block.ModBlocks;
import com.immortalstorage.immortalstorage.client.keybind.ImmortalStorageKeybinds;
import com.immortalstorage.immortalstorage.client.render.SourceVeinRenderer;
import com.immortalstorage.immortalstorage.client.render.SourceVeinManagerRenderer;
import com.immortalstorage.immortalstorage.client.render.SpiritStaffBuildPreview;
import com.immortalstorage.immortalstorage.client.render.XianqiaoManagerRenderer;
import com.immortalstorage.immortalstorage.client.render.WorldShardMinerRenderer;
import com.immortalstorage.immortalstorage.client.render.YuanLightRenderer;
import com.immortalstorage.immortalstorage.client.render.MiniatureImmortalRuinRenderer;
import com.immortalstorage.immortalstorage.client.render.SourceVeinOutputDecorator;
import com.immortalstorage.immortalstorage.client.render.StabilizedMiniatureImmortalRuinRenderer;
import com.immortalstorage.immortalstorage.client.render.EntangledStabilizedMiniatureImmortalRuinRenderer;
import com.immortalstorage.immortalstorage.client.render.AdvancedStabilizedMiniatureImmortalRuinRenderer;
import com.immortalstorage.immortalstorage.client.render.AdvancedEntangledStabilizedMiniatureImmortalRuinRenderer;
import com.immortalstorage.immortalstorage.client.render.AdvancedXianqiaoInterfaceRenderer;
import com.immortalstorage.immortalstorage.client.screen.ImmortalFurnaceScreen;
import com.immortalstorage.immortalstorage.client.screen.KongqiaoScreen;
import com.immortalstorage.immortalstorage.client.screen.SourceVeinScreen;
import com.immortalstorage.immortalstorage.client.screen.XianqiaoStorageScreen;
import com.immortalstorage.immortalstorage.client.screen.XianqiaoInterfaceScreen;
import com.immortalstorage.immortalstorage.client.screen.AdvancedXianqiaoInterfaceScreen;
import com.immortalstorage.immortalstorage.client.screen.XianqiaoRedstoneInterfaceScreen;
import com.immortalstorage.immortalstorage.client.screen.TreasureBasinScreen;
import com.immortalstorage.immortalstorage.client.screen.WorldShardMinerScreen;
import com.immortalstorage.immortalstorage.client.screen.SourceVeinManagerScreen;
import com.immortalstorage.immortalstorage.client.screen.StabilizedMiniatureImmortalRuinScreen;
import com.immortalstorage.immortalstorage.client.screen.MiniatureImmortalRuinScreen;
import com.immortalstorage.immortalstorage.client.screen.EntangledMiniatureRuinScreen;
import com.immortalstorage.immortalstorage.client.screen.AdvancedStabilizedMiniatureImmortalRuinScreen;
import com.immortalstorage.immortalstorage.client.screen.AdvancedEntangledMiniatureRuinScreen;
import com.immortalstorage.immortalstorage.client.screen.SimulatedReincarnationFurnaceScreen;
import com.immortalstorage.immortalstorage.client.screen.SimulatedSpiritFieldScreen;
import com.immortalstorage.immortalstorage.client.screen.EnergyCrystalScreen;
import com.immortalstorage.immortalstorage.client.render.SimulatedSpiritFieldRenderer;
import com.immortalstorage.immortalstorage.block.entity.ModBlockEntities;
import com.immortalstorage.immortalstorage.item.ModItems;
import com.immortalstorage.immortalstorage.item.custom.SpiritStaffItem;
import com.immortalstorage.immortalstorage.menu.ModMenus;
import com.immortalstorage.immortalstorage.network.ModPayloads;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.item.ItemProperties;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.ModContainer;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;
import net.neoforged.neoforge.client.event.RegisterMenuScreensEvent;
import net.neoforged.neoforge.client.event.ModelEvent;
import net.neoforged.neoforge.client.event.RegisterItemDecorationsEvent;
import net.neoforged.neoforge.client.gui.ConfigurationScreen;
import net.neoforged.neoforge.client.gui.IConfigScreenFactory;
import net.neoforged.neoforge.network.PacketDistributor;
import net.neoforged.fml.event.lifecycle.FMLClientSetupEvent;

public final class ClientSetup {
    public static void init(IEventBus modBus, IEventBus forgeBus, ModContainer modContainer) {
        modContainer.registerExtensionPoint(IConfigScreenFactory.class,
                (container, parent) -> new ConfigurationScreen(container, parent));
        modBus.addListener(ClientSetup::clientSetup);
        modBus.addListener(ClientSetup::registerScreens);
        modBus.addListener(ClientSetup::registerRenderers);
        modBus.addListener(ClientSetup::addEntityLayers);
        modBus.addListener(ClientSetup::registerAdditionalModels);
        modBus.addListener(ClientSetup::registerItemDecorations);
        ImmortalStorageKeybinds.init(modBus, forgeBus);
        forgeBus.addListener(ClientItemTooltips::onTooltip);
        forgeBus.addListener(XianqiaoPickInput::onPick);
        forgeBus.addListener(ClientRealmSnowfall::onClientTick);
        forgeBus.addListener(ClientRealmBoundary::tick);
        SpiritStaffBuildPreview.init(forgeBus);
        forgeBus.addListener(com.immortalstorage.immortalstorage.client.render.OneQiBeamRenderer::render);
        forgeBus.addListener(com.immortalstorage.immortalstorage.client.render.DomainExpansionHighlight::render);
        forgeBus.addListener(com.immortalstorage.immortalstorage.client.render.ToolLocatorRenderer::render);
        forgeBus.addListener(com.immortalstorage.immortalstorage.client.render.ToolLocatorClient::onTick);
        forgeBus.addListener(com.immortalstorage.immortalstorage.client.render.TimeShiftBorderRenderer::render);
        forgeBus.addListener(ClientSetup::onMouseScroll);
    }

    private static void clientSetup(final FMLClientSetupEvent e) {
        e.enqueueWork(() -> {
            net.minecraft.client.renderer.ItemBlockRenderTypes.setRenderLayer(
                    ModBlocks.ENERGY_CRYSTAL.get(), net.minecraft.client.renderer.RenderType.translucent());
            if (ModBlocks.MANA_CRYSTAL != null) {
                net.minecraft.client.renderer.ItemBlockRenderTypes.setRenderLayer(
                        ModBlocks.MANA_CRYSTAL.get(), net.minecraft.client.renderer.RenderType.translucent());
            }
            if (ModBlocks.SOURCE_CRYSTAL != null) {
                net.minecraft.client.renderer.ItemBlockRenderTypes.setRenderLayer(
                        ModBlocks.SOURCE_CRYSTAL.get(), net.minecraft.client.renderer.RenderType.translucent());
            }
            ItemProperties.register(
                    ModItems.SPIRIT_STAFF.get(),
                    ResourceLocation.fromNamespaceAndPath(ImmortalStorageMod.MODID, "staff_mode"),
                    (stack, level, entity, seed) -> SpiritStaffItem.getMode(stack));
            ItemProperties.register(
                    ModItems.IMMORTAL_ARTIFACT.get(),
                    ResourceLocation.fromNamespaceAndPath(ImmortalStorageMod.MODID, "staff_mode"),
                    (stack, level, entity, seed) -> SpiritStaffItem.getMode(stack));
            ItemProperties.register(
                    ModItems.IMMORTAL_ARTIFACT.get(),
                    ResourceLocation.fromNamespaceAndPath(ImmortalStorageMod.MODID, "artifact_tool"),
                    (stack, level, entity, seed) -> {
                        if (!(entity instanceof net.minecraft.world.entity.player.Player player) || level == null) return 0.0F;
                        var clientHit = net.minecraft.client.Minecraft.getInstance().hitResult;
                        if (clientHit instanceof net.minecraft.world.phys.EntityHitResult entityHit
                                && entityHit.getEntity() instanceof net.neoforged.neoforge.common.IShearable) {
                            return 4.0F;
                        }
                        var hit = clientHit;
                        if (!(hit instanceof net.minecraft.world.phys.BlockHitResult blockHit)) return 0.0F;
                        return SpiritStaffItem.miningVisual(stack, level.getBlockState(blockHit.getBlockPos()));
                    });
            com.immortalstorage.immortalstorage.compat.CompatManager.initializeClientIntegrations();
        });
    }

    private static void registerScreens(RegisterMenuScreensEvent e) {
        e.register(ModMenus.KONGQIAO.get(), KongqiaoScreen::new);
        e.register(ModMenus.XIANQIAO_STORAGE.get(), XianqiaoStorageScreen::new);
        e.register(ModMenus.XIANQIAO_INTERFACE.get(), XianqiaoInterfaceScreen::new);
        e.register(ModMenus.ADVANCED_XIANQIAO_INTERFACE.get(), AdvancedXianqiaoInterfaceScreen::new);
        e.register(ModMenus.XIANQIAO_REDSTONE_INTERFACE.get(), XianqiaoRedstoneInterfaceScreen::new);
        e.register(ModMenus.IMMORTAL_FURNACE.get(), ImmortalFurnaceScreen::new);
        e.register(ModMenus.SIMULATED_REINCARNATION_FURNACE.get(), SimulatedReincarnationFurnaceScreen::new);
        e.register(ModMenus.SIMULATED_SPIRIT_FIELD.get(), SimulatedSpiritFieldScreen::new);
        e.register(ModMenus.ENERGY_CRYSTAL.get(), EnergyCrystalScreen::new);
        e.register(ModMenus.SOURCE_VEIN.get(), SourceVeinScreen::new);
        e.register(ModMenus.TREASURE_BASIN.get(), TreasureBasinScreen::new);
        e.register(ModMenus.WORLD_SHARD_MINER.get(), WorldShardMinerScreen::new);
        e.register(ModMenus.SOURCE_VEIN_MANAGER.get(), SourceVeinManagerScreen::new);
        e.register(ModMenus.STABILIZED_MINIATURE_IMMORTAL_RUIN.get(),
                (com.immortalstorage.immortalstorage.menu.custom.StabilizedMiniatureImmortalRuinMenu menu,
                 net.minecraft.world.entity.player.Inventory inv, net.minecraft.network.chat.Component title)
                        -> new StabilizedMiniatureImmortalRuinScreen<>(menu, inv, title));
        e.register(ModMenus.SPIRIT_COMPRESSOR.get(), com.immortalstorage.immortalstorage.client.screen.SpiritCompressorScreen::new);
        e.register(ModMenus.MINIATURE_IMMORTAL_RUIN.get(), MiniatureImmortalRuinScreen::new);
        e.register(ModMenus.ENTANGLED_MINIATURE_IMMORTAL_RUIN.get(), EntangledMiniatureRuinScreen::new);
        e.register(ModMenus.ADVANCED_STABILIZED_MINIATURE_IMMORTAL_RUIN.get(), AdvancedStabilizedMiniatureImmortalRuinScreen::new);
        e.register(ModMenus.ADVANCED_ENTANGLED_MINIATURE_IMMORTAL_RUIN.get(), AdvancedEntangledMiniatureRuinScreen::new);
    }

    private static void registerRenderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerBlockEntityRenderer(ModBlockEntities.XIANQIAO_MANAGER.get(), XianqiaoManagerRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.ADVANCED_XIANQIAO_INTERFACE.get(), AdvancedXianqiaoInterfaceRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.SOURCE_VEIN.get(), SourceVeinRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.SOURCE_VEIN_MANAGER.get(), SourceVeinManagerRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.WORLD_SHARD_MINER.get(), WorldShardMinerRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.YUAN_LIGHT.get(), YuanLightRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.MINIATURE_IMMORTAL_RUIN.get(), MiniatureImmortalRuinRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.STABILIZED_MINIATURE_IMMORTAL_RUIN.get(), StabilizedMiniatureImmortalRuinRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.ENTANGLED_STABILIZED_MINIATURE_IMMORTAL_RUIN.get(), EntangledStabilizedMiniatureImmortalRuinRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.ADVANCED_STABILIZED_MINIATURE_IMMORTAL_RUIN.get(), AdvancedStabilizedMiniatureImmortalRuinRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.ADVANCED_ENTANGLED_STABILIZED_MINIATURE_IMMORTAL_RUIN.get(), AdvancedEntangledStabilizedMiniatureImmortalRuinRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.SIMULATED_REINCARNATION_FURNACE.get(),
                com.immortalstorage.immortalstorage.client.render.SimulatedReincarnationFurnaceRenderer::new);
        event.registerBlockEntityRenderer(ModBlockEntities.SIMULATED_SPIRIT_FIELD.get(),
                SimulatedSpiritFieldRenderer::new);
    }

    private static void addEntityLayers(EntityRenderersEvent.AddLayers event) {
        for (var skin : event.getSkins()) {
            var renderer = event.getSkin(skin);
            if (renderer instanceof net.minecraft.client.renderer.entity.player.PlayerRenderer playerRenderer) {
                playerRenderer.addLayer(new com.immortalstorage.immortalstorage.client.render.AuraGuardElytraLayer(
                        playerRenderer, event.getEntityModels()));
            }
        }
    }

    private static void registerAdditionalModels(ModelEvent.RegisterAdditional event) {
        for (String model : new String[]{"immortal_artifact_pick", "immortal_artifact_axe",
                "immortal_artifact_shovel", "immortal_artifact_hoe", "immortal_artifact_shears"}) {
            event.register(net.minecraft.client.resources.model.ModelResourceLocation.standalone(
                    ResourceLocation.fromNamespaceAndPath(ImmortalStorageMod.MODID, "item/" + model)));
        }
        for (var item : net.minecraft.core.registries.BuiltInRegistries.ITEM) {
            if (!(item instanceof com.immortalstorage.immortalstorage.item.SourceVeinBlockItem)) continue;
            ResourceLocation id = net.minecraft.core.registries.BuiltInRegistries.ITEM.getKey(item);
            event.register(net.minecraft.client.resources.model.ModelResourceLocation.standalone(
                    ResourceLocation.fromNamespaceAndPath(
                            id.getNamespace(), "item/" + id.getPath() + "_base")));
        }
    }

    private static void registerItemDecorations(RegisterItemDecorationsEvent event) {
        for (var item : net.minecraft.core.registries.BuiltInRegistries.ITEM) {
            if (item instanceof com.immortalstorage.immortalstorage.item.SourceVeinBlockItem) {
                event.register(item, SourceVeinOutputDecorator.INSTANCE);
            }
        }

    }

    /**
     * Sneak+scroll with the time-shift staff cycles its permanent tier on the
     * server.  The event is cancelled so the same scroll does not also move the
     * hotbar selection, exactly like the spirit staff's own scroll binding.
     */
    private static void onMouseScroll(net.neoforged.neoforge.client.event.InputEvent.MouseScrollingEvent event) {
        Minecraft minecraft = Minecraft.getInstance();
        Player player = minecraft.player;
        if (player == null || minecraft.screen != null || !player.isShiftKeyDown()) return;
        Item staff = ModItems.TIME_SHIFT_STAFF.get();
        if (player.getMainHandItem().getItem() != staff && player.getOffhandItem().getItem() != staff) return;
        event.setCanceled(true);
        PacketDistributor.sendToServer(new ModPayloads.TimeShiftTier(event.getScrollDeltaY() > 0.0D ? 1 : -1));
    }

    private ClientSetup() {}
}

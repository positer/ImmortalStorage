package com.immortalstorage.immortalstorage;

import com.immortalstorage.immortalstorage.advancement.ImmortalStorageCriteriaTriggers;
import com.immortalstorage.immortalstorage.block.ModBlocks;
import com.immortalstorage.immortalstorage.block.entity.ModBlockEntities;
import com.immortalstorage.immortalstorage.config.ImmortalStorageConfig;
import com.immortalstorage.immortalstorage.config.ImmortalStorageClientConfig;
import com.immortalstorage.immortalstorage.data.ModDataGeneration;
import com.immortalstorage.immortalstorage.dimension.ImmortalStorageDimensions;
import com.immortalstorage.immortalstorage.effect.ModEffects;
import com.immortalstorage.immortalstorage.enchantment.ModEnchantments;
import com.immortalstorage.immortalstorage.entity.ModEntities;
import com.immortalstorage.immortalstorage.item.ModCreativeTabs;
import com.immortalstorage.immortalstorage.item.ModDataComponents;
import com.immortalstorage.immortalstorage.item.ModItems;
import com.immortalstorage.immortalstorage.loot.ModLootModifiers;
import com.immortalstorage.immortalstorage.menu.ModMenus;
import com.immortalstorage.immortalstorage.network.ModNetwork;
import com.immortalstorage.immortalstorage.player.ModAttachments;
import com.immortalstorage.immortalstorage.recipe.ModRecipes;
import com.immortalstorage.immortalstorage.sound.ModSounds;
import com.immortalstorage.immortalstorage.villager.ModVillagers;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.config.ModConfig;
import net.neoforged.fml.event.lifecycle.FMLCommonSetupEvent;
import net.neoforged.fml.loading.FMLEnvironment;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

@Mod(ImmortalStorageMod.MODID)
public class ImmortalStorageMod {
    public static final String MODID = "immortalstorage";
    public static final Logger LOG = LoggerFactory.getLogger("ImmortalStorage");

    public ImmortalStorageMod(IEventBus modBus, ModContainer modContainer) {
        IEventBus fbus = NeoForge.EVENT_BUS;

        net.neoforged.neoforge.common.NeoForgeMod.enableMilkFluid();
        com.immortalstorage.immortalstorage.api.source.ImmortalStorageChargeProviders.registerBuiltins();
        modBus.addListener(ImmortalStorageMod::commonSetup);

        ModAttachments.ATTACHMENT_TYPES.register(modBus);
        ModDataComponents.DATA_COMPONENTS.register(modBus);
        ModItems.ITEMS.register(modBus);
        ModCreativeTabs.TABS.register(modBus);
        ModBlocks.BLOCKS.register(modBus);
        ModBlockEntities.BLOCK_ENTITIES.register(modBus);
        ModEntities.ENTITIES.register(modBus);
        ModMenus.MENUS.register(modBus);
        ModRecipes.RECIPE_TYPES.register(modBus);
        ModRecipes.RECIPE_SERIALIZERS.register(modBus);
        ModEffects.EFFECTS.register(modBus);
        ModSounds.SOUNDS.register(modBus);
        ModLootModifiers.LOOT_MODIFIERS.register(modBus);
        ModVillagers.POI_TYPES.register(modBus);
        ModVillagers.PROFESSIONS.register(modBus);
        ImmortalStorageDimensions.CHUNK_GENERATOR_CODECS.register(modBus);
        ImmortalStorageDimensions.register();
        modBus.register(ImmortalStorageCriteriaTriggers.class);

        modBus.addListener(net.neoforged.neoforge.data.event.GatherDataEvent.Client.class, ModDataGeneration::gatherData);
        modBus.addListener(net.neoforged.neoforge.data.event.GatherDataEvent.Server.class, ModDataGeneration::gatherData);
        modBus.addListener(ModBlockEntities::registerCapabilities);
        modBus.addListener(com.immortalstorage.immortalstorage.gametest.EnchantmentMachineGameTest::register);

        modContainer.registerConfig(ModConfig.Type.COMMON, ImmortalStorageConfig.SPEC, "immortalstorage-common.toml");
        modContainer.registerConfig(ModConfig.Type.CLIENT, ImmortalStorageClientConfig.SPEC, "immortalstorage-client.toml");
        if (FMLEnvironment.getDist() == Dist.CLIENT) {
            com.immortalstorage.immortalstorage.client.ClientSetup.init(modBus, fbus, modContainer);
        }

        modBus.addListener(ModNetwork::register);

        com.immortalstorage.immortalstorage.compat.CompatManager.initializeOptionalIntegrations(modBus);
        com.immortalstorage.immortalstorage.compat.CompatManager.logCompat();

        NeoForge.EVENT_BUS.register(this);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.locator.ToolLocatorManager::onServerTick);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.dimension.DomainExpansionManager::onServerTick);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.locator.ToolLocatorManager::onChunkLoad);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.locator.ToolLocatorManager::onChunkUnload);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.locator.ToolLocatorManager::onServerStopped);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.locator.ToolLocatorLootCatalog::onServerStarted);
        NeoForge.EVENT_BUS.register(new com.immortalstorage.immortalstorage.event.CommonEvents());
        NeoForge.EVENT_BUS.register(new com.immortalstorage.immortalstorage.event.RealmTickRateEvents());
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.timeshift.TimeShiftService::onPlayerLoggedIn);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.timeshift.TimeShiftService::onPlayerChangedDimension);
        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.timeshift.TimeShiftService::onBlockBreak);

        NeoForge.EVENT_BUS.addListener(com.immortalstorage.immortalstorage.command.ImmortalStorageCommands::register);
    }

    private static void commonSetup(FMLCommonSetupEvent event) {
        event.enqueueWork(com.immortalstorage.immortalstorage.api.source.ImmortalStorageChargeProviders::freezeRegistration);
        event.enqueueWork(com.immortalstorage.immortalstorage.api.worldshard.WorldShardApi::freezeRegistration);
        event.enqueueWork(com.immortalstorage.immortalstorage.api.machine.MachinePolicyApi::freezeRegistration);
        event.enqueueWork(com.immortalstorage.immortalstorage.spiritfield.SimulatedSpiritFieldCropCatalog::freezeRegistration);
    }

    @SubscribeEvent
    public void onAddReloadListener(net.neoforged.neoforge.event.AddServerReloadListenersEvent event) {
        event.addListener(net.minecraft.resources.Identifier.fromNamespaceAndPath(com.immortalstorage.immortalstorage.ImmortalStorageMod.MODID, "world_shard_miner"), new com.immortalstorage.immortalstorage.worldshard.WorldShardMinerReloadListener(
                event.getRegistryAccess()));
        event.addListener(net.minecraft.resources.Identifier.fromNamespaceAndPath(com.immortalstorage.immortalstorage.ImmortalStorageMod.MODID, "world_shard_loot"), new com.immortalstorage.immortalstorage.worldshard.WorldShardLootReloadListener(
                event.getRegistryAccess()));
        event.addListener(net.minecraft.resources.Identifier.fromNamespaceAndPath(com.immortalstorage.immortalstorage.ImmortalStorageMod.MODID, "source_definitions"), new com.immortalstorage.immortalstorage.source.definition.SourceDefinitionReloadListener());
        event.addListener(net.minecraft.resources.Identifier.fromNamespaceAndPath(com.immortalstorage.immortalstorage.ImmortalStorageMod.MODID, "tool_locator"), new com.immortalstorage.immortalstorage.locator.ToolLocatorReloadListener());
        event.addListener(net.minecraft.resources.Identifier.fromNamespaceAndPath(com.immortalstorage.immortalstorage.ImmortalStorageMod.MODID, "simulated_spirit_field_crops"), new com.immortalstorage.immortalstorage.spiritfield.SimulatedSpiritFieldCropCatalog.ReloadListener());
        event.addListener(net.minecraft.resources.Identifier.fromNamespaceAndPath(com.immortalstorage.immortalstorage.ImmortalStorageMod.MODID, "machine_policies"), new com.immortalstorage.immortalstorage.machine.MachinePolicyReloadListener());
    }

    @SubscribeEvent
    public void onServerStarted(net.neoforged.neoforge.event.server.ServerStartedEvent event) {
        com.immortalstorage.immortalstorage.worldshard.WorldShardMinerModes.rebuildPools(event.getServer());
        LOG.info("Rebuilt world shard miner ore catalogs from final server worldgen, generation {}",
                com.immortalstorage.immortalstorage.worldshard.WorldShardMinerModes.generation());
    }

    @SubscribeEvent
    public void onDatapackSync(net.neoforged.neoforge.event.OnDatapackSyncEvent event) {
        event.sendRecipes(com.immortalstorage.immortalstorage.recipe.ModRecipes.IMMORTAL_FURNACE_TYPE.get());
        if (event.getPlayer() == null) com.immortalstorage.immortalstorage.locator.ToolLocatorSettings.tagsChanged();
        com.immortalstorage.immortalstorage.compressor.SpiritCompressorRecipes.invalidate();
        var server = event.getPlayerList().getServer();
        if(event.getPlayer()==null)com.immortalstorage.immortalstorage.locator.ToolLocatorLootCatalog.rebuild(server);
        var packet = new com.immortalstorage.immortalstorage.network.SpiritCompressorSync(
                com.immortalstorage.immortalstorage.compressor.SpiritCompressorRecipes.allEntries(server.overworld()));
        if (event.getPlayer() == null) net.neoforged.neoforge.network.PacketDistributor.sendToAllPlayers(packet);
        else net.neoforged.neoforge.network.PacketDistributor.sendToPlayer(event.getPlayer(), packet);
        if (event.getPlayer() != null) return;
        com.immortalstorage.immortalstorage.worldshard.WorldShardMinerModes.rebuildPools(
                event.getPlayerList().getServer());
        LOG.info("Rebuilt world shard miner ore catalogs after global datapack reload, generation {}. "
                        + "Worldgen biome-modifier changes still require a server restart to be fully reflected",
                com.immortalstorage.immortalstorage.worldshard.WorldShardMinerModes.generation());
    }
}

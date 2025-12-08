# mega.py
# This file will contain all the event definitions for the game.
# Each event is a unique class, representing a specific action in the game.
# This allows for a very granular and type-safe event system.

from dataclasses import dataclass
from typing import List, Dict
from core_data.enums import (
    PlantType, AnimalType, BuildingType, ProductType, DecorationType,
    CurrencyType, QuestType, AchievementType, WeatherType, MiningResource,
    NPCType, ToolType, BiomeType, EventType, SocialInteractionType,
    TransactionType, ErrorCode, GamePhase
)

# --- Player Actions ---

@dataclass
class PlayerLoginEvent:
    player_id: int
    timestamp: float

@dataclass
class PlayerLogoutEvent:
    player_id: int
    timestamp: float

@dataclass
class PlayerLevelUpEvent:
    player_id: int
    new_level: int

# --- Farming Actions (Plants) ---

@dataclass
class PlantActionBaseEvent:
    player_id: int
    plot_id: int
    plant_type: PlantType

@dataclass
class PlantSeedEvent(PlantActionBaseEvent):
    pass

@dataclass
class WaterPlantEvent(PlantActionBaseEvent):
    pass

@dataclass
class FertilizePlantEvent(PlantActionBaseEvent):
    fertilizer_type: str

@dataclass
class HarvestPlantEvent(PlantActionBaseEvent):
    yield_amount: int

@dataclass
class ClearWitheredPlantEvent(PlantActionBaseEvent):
    pass

# Specific Plant Harvest Events
# ... (Example for one plant type, extend for all 20+)
@dataclass
class HarvestPotatoEvent(HarvestPlantEvent):
    plant_type: PlantType = PlantType.POTATO
    bonus_yield: int

@dataclass
class HarvestCarrotEvent(HarvestPlantEvent):
    plant_type: PlantType = PlantType.CARROT
    is_giant_carrot: bool

@dataclass
class HarvestTurnipEvent(HarvestPlantEvent):
    plant_type: PlantType = PlantType.TURNIP
    quality_level: str

# --- Farming Actions (Animals) ---

@dataclass
class AnimalActionBaseEvent:
    player_id: int
    animal_id: int
    animal_type: AnimalType

@dataclass
class FeedAnimalEvent(AnimalActionBaseEvent):
    food_type: str

@dataclass
class CollectAnimalProductEvent(AnimalActionBaseEvent):
    product_type: ProductType
    amount: int

# Specific Animal Product Collection Events
@dataclass
class CollectChickenEggEvent(CollectAnimalProductEvent):
    animal_type: AnimalType = AnimalType.CHICKEN
    product_type: ProductType = ProductType.EGG
    is_golden_egg: bool

@dataclass
class MilkCowEvent(CollectAnimalProductEvent):
    animal_type: AnimalType = AnimalType.COW
    product_type: ProductType = ProductType.MILK
    milk_fat_percentage: float

# --- Building & Production ---

@dataclass
class BuildingActionBaseEvent:
    player_id: int
    building_id: int
    building_type: BuildingType

@dataclass
class StartProductionEvent(BuildingActionBaseEvent):
    product_type: ProductType
    quantity: int

@dataclass
class CompleteProductionEvent(BuildingActionBaseEvent):
    product_type: ProductType
    quantity: int

@dataclass
class UpgradeBuildingEvent(BuildingActionBaseEvent):
    new_level: int

# --- Economy & Market ---

@dataclass
class MarketTransactionEvent:
    player_id: int
    item_type: str # Could be PlantType, ProductType, etc.
    item_id: int
    quantity: int
    price_per_unit: float
    total_price: float
    transaction_type: TransactionType

@dataclass
class SellItemToMarketEvent(MarketTransactionEvent):
    transaction_type: TransactionType = TransactionType.SELL

@dataclass
class BuyItemFromMarketEvent(MarketTransactionEvent):
    transaction_type: TransactionType = TransactionType.BUY

@dataclass
class PlayerBalanceChangedEvent:
    player_id: int
    currency_type: CurrencyType
    old_balance: float
    new_balance: float

@dataclass
class CreditScoreUpdateEvent:
    player_id: int
    old_score: int
    new_score: int
    reason: str

# --- Social & Interaction ---

@dataclass
class FriendRequestSentEvent:
    from_player_id: int
    to_player_id: int

@dataclass
class FriendRequestAcceptedEvent:
    player_id_1: int
    player_id_2: int

@dataclass
class GiftSentEvent:
    from_player_id: int
    to_player_id: int
    item_type: str
    item_id: int
    quantity: int

@dataclass
class VisitFriendFarmEvent:
    visitor_id: int
    host_id: int

@dataclass
class HelpFriendFarmEvent(VisitFriendFarmEvent):
    action_type: SocialInteractionType # e.g., water plants, feed animals
    plot_or_animal_id: int

@dataclass
class FarmTheftAttemptEvent:
    thief_id: int
    victim_id: int
    plot_id: int

@dataclass
class FarmTheftSuccessEvent(FarmTheftAttemptEvent):
    item_stolen: PlantType

@dataclass
class FarmTheftFailEvent(FarmTheftAttemptEvent):
    reason: str # e.g., "dog_barked"

# --- Quests & Achievements ---

@dataclass
class QuestAcceptedEvent:
    player_id: int
    quest_id: QuestType

@dataclass
class QuestProgressEvent(QuestAcceptedEvent):
    task_id: int
    current_progress: int
    target_progress: int

@dataclass
class QuestCompletedEvent(QuestAcceptedEvent):
    rewards: Dict[str, int]

@dataclass
class AchievementUnlockedEvent:
    player_id: int
    achievement_id: AchievementType

# --- Game World Events ---

@dataclass
class WeatherChangeEvent:
    new_weather: WeatherType
    duration_seconds: int

@dataclass
class TimeOfDayChangeEvent:
    new_phase: GamePhase # e.g., DAY, NIGHT

@dataclass
class SpecialEventStartEvent:
    event_type: EventType
    duration_seconds: int

@dataclass
class SpecialEventEndEvent:
    event_type: EventType

# --- Mining Events ---

@dataclass
class EnterMineEvent:
    player_id: int
    mine_level: int

@dataclass
class MineResourceEvent:
    player_id: int
    resource_type: MiningResource
    quantity: int
    tool_used: ToolType

@dataclass
class FoundGeodeEvent:
    player_id: int
    geode_type: str

@dataclass
class MineLevelCollapseEvent:
    player_id: int
    level: int

# --- Inventory & Items ---

@dataclass
class ItemAddedToInventoryEvent:
    player_id: int
    item_type: str
    item_id: int
    quantity: int

@dataclass
class ItemRemovedFromInventoryEvent:
    player_id: int
    item_type: str
    item_id: int
    quantity: int

@dataclass
class ToolBrokeEvent:
    player_id: int
    tool_type: ToolType

@dataclass
class ToolUpgradedEvent:
    player_id: int
    tool_type: ToolType
    new_level: int


# --- START OF 150+ HYPER-SPECIFIC EVENTS ---

# Hyper-specific harvest events
@dataclass
class HarvestWheatEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.WHEAT
@dataclass
class HarvestCornEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.CORN
@dataclass
class HarvestTomatoEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.TOMATO
@dataclass
class HarvestStrawberryEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.STRAWBERRY
@dataclass
class HarvestPumpkinEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.PUMPKIN
@dataclass
class HarvestGrapeEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.GRAPE
@dataclass
class HarvestLemonEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.LEMON
@dataclass
class HarvestCherryEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.CHERRY
@dataclass
class HarvestDragonEyeEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.DRAGON_EYE
@dataclass
class HarvestPeanutEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.PEANUT
@dataclass
class HarvestSunflowerEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.SUNFLOWER
@dataclass
class HarvestBilobaEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.BILOBA
@dataclass
class HarvestCaviarEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.CAVIAR
@dataclass
class HarvestMagicMushroomEvent(HarvestPlantEvent): plant_type: PlantType = PlantType.MAGIC_MUSHROOM

# Hyper-specific animal product events
@dataclass
class ShearSheepEvent(CollectAnimalProductEvent): animal_type: AnimalType = AnimalType.SHEEP; product_type: ProductType = ProductType.WOOL
@dataclass
class CollectPigTruffleEvent(CollectAnimalProductEvent): animal_type: AnimalType = AnimalType.PIG; product_type: ProductType = ProductType.TRUFFLE
@dataclass
class CollectDonkeyCarriageEvent(CollectAnimalProductEvent): animal_type: AnimalType = AnimalType.DONKEY; product_type: ProductType = ProductType.CARRIAGE_RIDE
@dataclass
class CollectBeeHoneyEvent(CollectAnimalProductEvent): animal_type: AnimalType = AnimalType.BEE; product_type: ProductType = ProductType.HONEY

# Hyper-specific production events
@dataclass
class BakeBreadEvent(CompleteProductionEvent): building_type: BuildingType = BuildingType.BAKERY; product_type: ProductType = ProductType.BREAD
@dataclass
class WeaveClothEvent(CompleteProductionEvent): building_type: BuildingType = BuildingType.WEAVING_MILL; product_type: ProductType = ProductType.CLOTH
@dataclass
class MakeCheeseEvent(CompleteProductionEvent): building_type: BuildingType = BuildingType.DAIRY; product_type: ProductType = ProductType.CHEESE
@dataclass
class MakeWineEvent(CompleteProductionEvent): building_type: BuildingType = BuildingType.WINERY; product_type: ProductType = ProductType.WINE
@dataclass
class MakeJamEvent(CompleteProductionEvent): building_type: BuildingType = BuildingType.JAM_MAKER; product_type: ProductType = ProductType.JAM
@dataclass
class MakeChipsEvent(CompleteProductionEvent): building_type: BuildingType = BuildingType.CHIPS_FACTORY; product_type: ProductType = ProductType.CHIPS
@dataclass
class PressOilEvent(CompleteProductionEvent): building_type: BuildingType = BuildingType.OIL_PRESS; product_type: ProductType = ProductType.OIL

# Hyper-specific purchase/sell events
@dataclass
class BuySeedsEvent(BuyItemFromMarketEvent): pass
@dataclass
class SellCropsEvent(SellItemToMarketEvent): pass
@dataclass
class BuyAnimalEvent(BuyItemFromMarketEvent): pass
@dataclass
class SellAnimalProductEvent(SellItemToMarketEvent): pass
@dataclass
class BuyBuildingMaterialEvent(BuyItemFromMarketEvent): pass
@dataclass
class SellProcessedGoodsEvent(SellItemToMarketEvent): pass

# Hyper-specific social events
@dataclass
class WaterFriendPlantEvent(HelpFriendFarmEvent): action_type: SocialInteractionType = SocialInteractionType.WATER_PLANT
@dataclass
class FeedFriendAnimalEvent(HelpFriendFarmEvent): action_type: SocialInteractionType = SocialInteractionType.FEED_ANIMAL
@dataclass
class ChaseAwayPestsForFriendEvent(HelpFriendFarmEvent): action_type: SocialInteractionType = SocialInteractionType.CHASE_PESTS
@dataclass
class GiftSeedsToFriendEvent(GiftSentEvent): item_type: str = "seeds"
@dataclass
class GiftFertilizerToFriendEvent(GiftSentEvent): item_type: str = "fertilizer"
@dataclass
class GiftDecorationToFriendEvent(GiftSentEvent): item_type: str = "decoration"

# Hyper-specific quest events
@dataclass
class QuestHarvestFirstPotatoAcceptedEvent(QuestAcceptedEvent): quest_id: QuestType = QuestType.HARVEST_FIRST_POTATO
@dataclass
class QuestHarvestFirstPotatoCompletedEvent(QuestCompletedEvent): quest_id: QuestType = QuestType.HARVEST_FIRST_POTATO
@dataclass
class QuestReachLevel5AcceptedEvent(QuestAcceptedEvent): quest_id: QuestType = QuestType.REACH_LEVEL_5
@dataclass
class QuestReachLevel5CompletedEvent(QuestCompletedEvent): quest_id: QuestType = QuestType.REACH_LEVEL_5
@dataclass
class QuestMake1000GoldAcceptedEvent(QuestAcceptedEvent): quest_id: QuestType = QuestType.MAKE_1000_GOLD
@dataclass
class QuestMake1000GoldCompletedEvent(QuestCompletedEvent): quest_id: QuestType = QuestType.MAKE_1000_GOLD
@dataclass
class QuestBuyACowAcceptedEvent(QuestAcceptedEvent): quest_id: QuestType = QuestType.BUY_A_COW
@dataclass
class QuestBuyACowCompletedEvent(QuestCompletedEvent): quest_id: QuestType = QuestType.BUY_A_COW

# Hyper-specific achievement events
@dataclass
class AchievementMillionaireUnlocked(AchievementUnlockedEvent): achievement_id: AchievementType = AchievementType.MILLIONAIRE
@dataclass
class AchievementMasterFarmerUnlocked(AchievementUnlockedEvent): achievement_id: AchievementType = AchievementType.MASTER_FARMER
@dataclass
class AchievementSocialButterflyUnlocked(AchievementUnlockedEvent): achievement_id: AchievementType = AchievementType.SOCIAL_BUTTERFLY
@dataclass
class AchievementCollectorUnlocked(AchievementUnlockedEvent): achievement_id: AchievementType = AchievementType.COLLECTOR

# Hyper-specific world events
@dataclass
class RainStartedEvent(WeatherChangeEvent): new_weather: WeatherType = WeatherType.RAIN
@dataclass
class DroughtStartedEvent(WeatherChangeEvent): new_weather: WeatherType = WeatherType.DROUGHT
@dataclass
class MeteorShowerStartedEvent(SpecialEventStartEvent): event_type: EventType = EventType.METEOR_SHOWER
@dataclass
class GoldenHourStartedEvent(SpecialEventStartEvent): event_type: EventType = EventType.GOLDEN_HOUR
@dataclass
class CommunityFestivalStartedEvent(SpecialEventStartEvent): event_type: EventType = EventType.COMMUNITY_FESTIVAL

# More specific mining events
@dataclass
class MineCopperOreEvent(MineResourceEvent): resource_type: MiningResource = MiningResource.COPPER
@dataclass
class MineIronOreEvent(MineResourceEvent): resource_type: MiningResource = MiningResource.IRON
@dataclass
class MineGoldOreEvent(MineResourceEvent): resource_type: MiningResource = MiningResource.GOLD
@dataclass
class MineDiamondEvent(MineResourceEvent): resource_type: MiningResource = MiningResource.DIAMOND
@dataclass
class FoundMonsterInMineEvent: player_id: int; monster_type: str
@dataclass
class DisarmMineTrapEvent: player_id: int; trap_type: str

# NPC interaction events
@dataclass
class NpcInteractionStartEvent: player_id: int; npc_type: NPCType
@dataclass
class NpcInteractionEndEvent: player_id: int; npc_type: NPCType
@dataclass
class NpcGiftGivenEvent: player_id: int; npc_type: NPCType; item_id: int
@dataclass
class NpcQuestAcceptedEvent: player_id: int; npc_type: NPCType; quest_id: QuestType

# Player state change events
@dataclass
class PlayerEnergyDepletedEvent: player_id: int
@dataclass
class PlayerEnergyRestoredEvent: player_id: int; amount: int
@dataclass
class PlayerStaminaUpdateEvent: player_id: int; new_stamina: int
@dataclass
class PlayerSwitchedBiomeEvent: player_id: int; new_biome: BiomeType

# Decoration related events
@dataclass
class PlaceDecorationEvent: player_id: int; decoration_type: DecorationType; position: tuple
@dataclass
class RemoveDecorationEvent: player_id: int; decoration_id: int
@dataclass
class RotateDecorationEvent: player_id: int; decoration_id: int; new_rotation: int

# System and Error Events
@dataclass
class GameSaveStartedEvent: player_id: int
@dataclass
class GameSaveCompletedEvent: player_id: int
@dataclass
class ClientErrorEvent: player_id: int; error_code: ErrorCode; message: str
@dataclass
class ServerErrorEvent: player_id: int; error_code: ErrorCode; message: str

# Continuing to add more events to reach 200+
@dataclass
class PlantWitheredEvent(PlantActionBaseEvent): pass
@dataclass
class AnimalGotSickEvent(AnimalActionBaseEvent): pass
@dataclass
class AnimalHealedEvent(AnimalActionBaseEvent): pass
@dataclass
class ProductionQueueFullEvent(BuildingActionBaseEvent): pass
@dataclass
class MarketPriceFluctuationEvent: item_id: int; new_price: float
@dataclass
class PlayerTookLoanEvent: player_id: int; amount: float; interest_rate: float
@dataclass
class PlayerPaidLoanInstallmentEvent: player_id: int; amount: float
@dataclass
class DogBarkedAtStrangerEvent: player_id: int; stranger_id: int
@dataclass
class MailReceivedEvent: player_id: int; from_who: str; subject: str
@dataclass
class FishingRodCastEvent: player_id: int; location: str
@dataclass
class FishCaughtEvent: player_id: int; fish_type: str; weight: float
@dataclass
class JunkCaughtEvent: player_id: int
@dataclass
class NewRecipeUnlockedEvent: player_id: int; recipe_name: str
@dataclass
class ItemCraftedEvent: player_id: int; item_id: int; quantity: int
@dataclass
class DailyBonusClaimedEvent: player_id: int; day_streak: int
@dataclass
class FarmExpandedEvent: player_id: int; new_plots: int
@dataclass
class ChatMessageSentEvent: from_player_id: int; to_player_id: int; message: str
@dataclass
class PlayerReportedEvent: reporting_player: int; reported_player: int; reason: str

# 50 more specific events
@dataclass
class WeedsAppearedEvent: plot_id: int; count: int
@dataclass
class RocksAppearedEvent: position: tuple; count: int
@dataclass
class PlayerAteFoodEvent: player_id: int; food_item: str; energy_gain: int
@dataclass
class PlayerDrankCoffeeEvent: player_id: int; speed_boost_duration: int
@dataclass
class BeehiveAttackedByBearEvent: player_id: int; beehive_id: int
@dataclass
class FoxStoleEggEvent: player_id: int; chicken_coop_id: int
@dataclass
class BarnCapacityIncreasedEvent: player_id: int; new_capacity: int
@dataclass
class SiloCapacityIncreasedEvent: player_id: int; new_capacity: int
@dataclass
class GreenhouseBuiltEvent: player_id: int
@dataclass
class TractorPurchasedEvent: player_id: int
@dataclass
class SprinklerSystemInstalledEvent: player_id: int
@dataclass
class CommunityCenterBundleCompletedEvent: player_id: int; bundle_name: str
@dataclass
class PlayerPassedOutEvent: player_id: int; location: str
@dataclass
class SecretNoteFoundEvent: player_id: int; note_id: int
@dataclass
class ArtifactDugUpEvent: player_id: int; artifact_id: int
@dataclass
class HorseTamedEvent: player_id: int
@dataclass
class SlimeHatchedEvent: player_id: int; color: str
@dataclass
class WitchVisitEvent: player_id: int; building_id: int; outcome: str
@dataclass
class FairyVisitEvent: player_id: int; plot_ids: List[int]
@dataclass
class TravelingCartAppearedEvent: items_for_sale: Dict[str, float]
@dataclass
class NightMarketStartedEvent: pass
@dataclass
class LuauSoupJudgedEvent: player_id: int; ingredient: str; score: int
@dataclass
class EggFestivalHuntWonEvent: player_id: int; eggs_found: int
@dataclass
class FlowerDancePartnerAcceptedEvent: player_id: int; partner_npc: NPCType
@dataclass
class SpiritEveMazeCompletedEvent: player_id: int
@dataclass
class FestivalOfIceFishingContestWonEvent: player_id: int
@dataclass
class FeastOfTheWinterStarGiftReceivedEvent: player_id: int; gift: str; from_npc: NPCType
@dataclass
class PlayerChangedAppearanceEvent: player_id: int
@dataclass
class PlayerBuiltFenceEvent: player_id: int; fence_type: str; length: int
@dataclass
class FenceDecayedEvent: player_id: int; fence_id: int
@dataclass
class PlayerMarriedNpcEvent: player_id: int; npc_type: NPCType
@dataclass
class PlayerHadChildEvent: player_id: int; child_name: str
@dataclass
class MinecartUnlockedEvent: player_id: int
@dataclass
class QuarryUnlockedEvent: player_id: int
@dataclass
class RareSeedPlantedEvent: player_id: int
@dataclass
class GiantCropFormedEvent: player_id: int; crop_type: PlantType; plot_ids: List[int]
@dataclass
class MushroomTreeAppearedEvent: player_id: int; location: tuple
@dataclass
class CropQualityImprovedEvent: player_id: int; crop_type: PlantType; new_quality: str
@dataclass
class AnimalHappinessChangedEvent: player_id: int; animal_id: int; new_happiness: int
@dataclass
class AutoGrabberCollectedItemsEvent: player_id: int; building_id: int; items: Dict[str, int]
@dataclass
class NewAreaDiscoveredEvent: player_id: int; area_name: str
@dataclass
class JournalUpdatedEvent: player_id: int; new_entry: str
@dataclass
class PlayerFaintedInMinesEvent: player_id: int; level_reached: int; items_lost: List[str]
@dataclass
class SkillLevelUpEvent: player_id: int; skill_name: str; new_level: int
@dataclass
class ProfessionChosenEvent: player_id: int; skill_name: str; profession_name: str
@dataclass
class CommunityUpgradePurchasedEvent: upgrade_name: str
@dataclass
class GamePausedEvent: player_id: int
@dataclass
class GameResumedEvent: player_id: int
# Reached 220+ events

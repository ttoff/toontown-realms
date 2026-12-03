# ServerSettings
# Created by drewc Apr 17 2024
from enum import IntEnum

from otp.settings.TOMLSettings import TOMLSettings
from toontown.toonbase.ClientSettings import EChatFilterMode
from toontown.toonbase.SettingsBase import SettingsCategory, StringSetting, ListSetting, EnumSetting, BoolSetting, IntegerSetting, FloatSetting


class ServerSettingsMgr(TOMLSettings):

    def __init__(self):
        TOMLSettings.__init__(self, 'config/server.toml')


ServerSettingsManager = ServerSettingsMgr()


# ('Toontown Central', "Donald's Dock", "Daisy Gardens", "Minnie's Melodyland", "The Brrrgh", "Donald's Dreamland")
class EStartingArea(IntEnum):
    TOONTOWN_CENTRAL = 2000
    DONALDS_DOCK = 1000
    DAISY_GARDENS = 5000
    MINNIES_MELODYLAND = 4000
    THE_BRRRGH = 3000
    DONALDS_DREAMLAND = 9000
    ACORN_ACRES = 6000
    ACORN_ACRES_CAMPSITE = 6100
    ACORN_ACRES_GOLF = 17000
    BOSSBOT_HQ = 10000
    SELLBOT_HQ = 11000
    CASHBOT_HQ = 12000
    LAWBOT_HQ = 13000
    TOONTOWN_CENTRAL_BETA = 21000
    DONALDS_DOCK_BETA = 26000
    DAISY_GARDENS_BETA = 22000
    MINNIES_MELODYLAND_BETA = 23000
    THE_BRRRGH_BETA = 25000
    DONALDS_DREAMLAND_BETA = 24000
    TOONLAND_FUNNY_FARM = 31000


class EServerChatFilterMode(IntEnum):
    DEFAULT = 0
    CENSOR = 1
    WHITELIST = 2

# == ACCESS ==
class ServerPassword(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = ''

class WhitelistedUsers(ListSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    TYPE = str
    DEFAULT = []
    LENGTH = -1

class NotWhitelistedMessage(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = "Your username is not whitelisted on this Realm."

class DefaultAccessLevel(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = "USER"

class MinimumAccessLevel(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = "NO_ACCESS"

class MaxPlayers(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = 16
    MIN = 2
    MAX = 128

class ServerPort(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = 7198
    MIN = 7198
    MAX = 7198

class PropGeneratorLockMinimumAccessLevel(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = 'MODERATOR'

class MagicWordCooldownBypassMinimumAccess(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_ACCESS
    DEFAULT = 'MODERATOR'

# == MODERATION ==
class ChatFilterMode(EnumSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_MODERATION
    ENUM = EServerChatFilterMode
    DEFAULT = EServerChatFilterMode.DEFAULT

class BanHardwareIDs(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_MODERATION
    DEFAULT = True

class BanUUIDs(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_MODERATION
    DEFAULT = True

class BanIPAddresses(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_MODERATION
    DEFAULT = True

class LogMagicWords(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_MODERATION
    DEFAULT = True

class GlobalChat(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

# == API ==
class AccessLevelEndpoint(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_API
    DEFAULT = 'localdb'

class ReportsEndpoint(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_API
    DEFAULT = 'local'

class ReportsEndpointAuthHeader(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_API
    DEFAULT = ""

class LoggingEndpoint(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_API
    DEFAULT = ""

class LoggingEndpointAuthHeader(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_API
    DEFAULT = ""

# == DISPLAY ==
class ServerDisplayName(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_DISPLAY
    DEFAULT = 'My Realm'

class ServerDescription(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_DISPLAY
    DEFAULT = 'A Toontown Realms Realm'

class ShowInPublicServerBrowser(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_DISPLAY
    DEFAULT = False

class ServerIconURL(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.SERVER_DISPLAY
    DEFAULT = 'https://toontownrealms.com/images/realms_icon.png'

# == GAME ==
class LegitMode(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class NerfsMode(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False  # Deprecated

class GagExperienceMultiplier(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 1
    MIN = 1
    MAX = 100

class PerBattleGagExperienceLimit(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 200
    MIN = 1
    MAX = 10000

class DoodleExperienceMultiplier(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 1
    MIN = 1
    MAX = 100

class MeritMultiplier(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 1
    MIN = 1
    MAX = 100

class StartAsMaxToon(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class NewToonStartingArea(EnumSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    ENUM = EStartingArea
    DEFAULT = EStartingArea.TOONTOWN_CENTRAL

class PropGenerator(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class ClassicFishingDocks(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False

class PlaygroundDisneyCharacters(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class ToontownCentralJukebox(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class BuildingHelpers(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class RaceGameEasterEgg(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class DetailedVehicleRotation(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class TimeZone(StringSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 'US/Eastern'

class SafezoneActivities(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class CogCountMultiplier(FloatSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 1.0
    MIN = 0.1
    MAX = 5.0

class ClassicAnimatedPropFaceOffDuration(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False

class PlaygroundPassiveHealingAmount(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 1
    MIN = 1
    MAX = 25

class FacilityReserveCogs(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class SelfToonUp(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class ClearGagInventoryOnDeath(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class ClearBossRewardInventoryOnDeath(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class KnockKnockDoorsHealing(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class YearRoundPresentTreasures(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class BossCombineGroupsUnder4Players(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class ExperimentalFeatures(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class DaisyGardensEasterEgg(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class ProRacerMode(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = False

class SpawnFieldOffices(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class BossParties(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class FishTargetsInPonds(IntegerSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 2
    MIN = 1
    MAX = 10

class SpawnCogs(BoolSetting):
    SETTINGS_FILE = ServerSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True
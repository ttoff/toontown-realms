# SettingsBase
# Created by drewc Apr 15 2024
import enum
from typing import Any, ClassVar

from direct.directnotify import DirectNotifyGlobal

from otp.settings.TOMLSettings import TOMLSettings
from toontown.datapack.DataPackManager import DataPackManager


class SettingsCategory(enum.Enum):
    GAME = 'GAME'
    SOUND = 'SOUND'
    VIDEO = 'VIDEO'
    RETRO = 'RETRO'
    SOCIAL = 'SOCIAL'
    ACCESSIBILITY = 'ACCESSIBILITY'
    SAVED = 'SAVED'
    CONTROL = 'CONTROL'
    HIDDEN = 'HIDDEN'

    # KEYBIND
    HOTKEY_MOVEMENT = 'MOVEMENT'
    HOTKEY_INTERACTION = 'INTERACTION'
    HOTKEY_DEBUG = 'DEBUG'
    HOTKEY_MISC = 'MISC'

    # SERVER ONLY
    SERVER_MODERATION = 'MODERATION'
    SERVER_ACCESS = 'ACCESS'
    SERVER_DISPLAY = 'DISPLAY'
    SERVER_API = 'API'

class SettingsWarning(enum.Enum):
    SWRestart = enum.auto()
    SWReload = enum.auto()
    SWEstate = enum.auto()
    SWStreet = enum.auto()


class SettingBase:
    notify = DirectNotifyGlobal.directNotify.newCategory('RealmsSettings')
    CATEGORY: ClassVar[SettingsCategory] = SettingsCategory.GAME
    PREFIX: ClassVar[str] = '?'
    DEFAULT: ClassVar[Any] = None
    CHANGE_WARNING: ClassVar[SettingsWarning | None] = None
    SETTINGS_FILE: ClassVar[TOMLSettings]

    @classmethod
    def set(cls, value, update=True) -> bool:
        cls.notify.info(f'Setting {cls.getSettingDisplayName()} to {value}')
        if cls.validate(value):
            settings = cls.SETTINGS_FILE
            settings.setSetting(cls.CATEGORY.value, cls.getSettingString(), value)
            if update:
                cls.onUpdate(value)
            return True
        return False

    @classmethod
    def validate(cls, value) -> bool:
        return True

    @classmethod
    def onUpdate(cls, value):
        return

    @classmethod
    def get(cls):
        cls.notify.debug(f'Fetching {cls.getSettingString()}')
        _val = cls.SETTINGS_FILE.get(cls.CATEGORY.value, {}).get(cls.getSettingString(), cls.DEFAULT)

        if not cls.validate(_val):
            return cls.DEFAULT
        return _val

    @classmethod
    def getSettingString(cls):
        return f'{cls.PREFIX}{cls.__name__}'

    @classmethod
    def getSettingDisplayName(cls):
        return DataPackManager.getLocalizedText(f'#Setting_{cls.getSettingString()}')

    @classmethod
    def getSettingDescription(cls):
        return DataPackManager.getLocalizedText(f'#SettingDesc_{cls.getSettingString()}', mustExist=True)


class BoolSetting(SettingBase):
    PREFIX = 'b'
    DEFAULT = True

    @classmethod
    def validate(cls, value) -> bool:
        return isinstance(value, bool)


class IntegerSetting(SettingBase):
    PREFIX: ClassVar[str] = 'i'
    MIN: ClassVar[int] = 0
    MAX: ClassVar[int] = 100
    STEP: ClassVar[int] = 1
    DEFAULT: ClassVar[int] = 0

    @classmethod
    def validate(cls, value) -> bool:
        if not isinstance(value, int):
            cls.notify.warning(f"setting {cls.__name__} to {value} failed: is not int")
            return False
        if not cls.MIN <= value <= cls.MAX:
            cls.notify.warning(f"setting {cls.__name__} to {value} failed: is not in range")
            return False
        return True


class FloatSetting(SettingBase):
    PREFIX: ClassVar[str] = 'f'
    MIN: ClassVar[float] = 0.0
    MAX: ClassVar[float] = 1.0
    DEFAULT: ClassVar[float] = 0.0

    @classmethod
    def validate(cls, value) -> bool:
        if not isinstance(value, (float, int)):
            return False
        if not cls.MIN <= value <= cls.MAX:
            cls.notify.warning(f"setting {cls.__name__} to {value} failed: is not in range")
            return False
        return True


class StringSetting(SettingBase):
    PREFIX: ClassVar[str] = 's'

    @classmethod
    def validate(cls, value):
        return isinstance(value, str)


class ListSetting(SettingBase):
    PREFIX: ClassVar[str] = 'l'
    TYPE: ClassVar[type] = Any
    LENGTH: ClassVar[int] = -1

    @classmethod
    def validate(cls, value):
        return isinstance(value, list)


class EnumSetting(IntegerSetting):
    ENUM = None

    @classmethod
    def set(cls, value, update=True) -> bool:
        cls.notify.debug(f'Setting {cls.getSettingDisplayName()} to {value}')
        if cls.validate(value):
            settings = cls.SETTINGS_FILE
            settings.setSetting(cls.CATEGORY.value, cls.getSettingString(), value)
            if update:
                cls.onUpdate(value)
            return True
        return False

    @classmethod
    def get(cls):
        cls.notify.debug(f'Fetching {cls.getSettingString()}')
        _val = cls.SETTINGS_FILE.get(cls.CATEGORY.value, {}).get(cls.getSettingString(), cls.DEFAULT)
        if isinstance(_val, int):
            _val = cls.ENUM(_val)
        if not cls.validate(_val):
            return cls.DEFAULT
        return _val

    @classmethod
    def validate(cls, value) -> bool:
        return True


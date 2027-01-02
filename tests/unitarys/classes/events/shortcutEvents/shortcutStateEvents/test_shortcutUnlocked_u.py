"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutUnlocked
    target = ShortcutTarget()
    mothers = (ShortcutStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "shortcutStateEvent",
        "event": "shortcut unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut unlocked event",
        "classDescription": "class contained all basic information/functinality of a shortcut unlocked event"
    }

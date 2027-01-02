"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutDisabled
    target = ShortcutTarget()
    mothers = (ShortcutStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "shortcutStateEvent",
        "event": "shortcut disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut disabled event",
        "classDescription": "class contained all basic information/functinality of a shortcut disabled event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutLocked
    target = ShortcutTarget()
    mothers = (ShortcutStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateEvent",
        "event": "shortcut locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut locked event",
        "classDescription": "class contained all basic information/functinality of a shortcut locked event"
    }

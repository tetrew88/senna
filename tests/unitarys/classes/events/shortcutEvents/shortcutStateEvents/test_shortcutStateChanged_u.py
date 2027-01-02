"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutStateChanged
    target = ShortcutTarget()
    mothers = (ShortcutStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "shortcutStateEvent",
        "event": "shortcut state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut state changed event",
        "classDescription": "class contained all basic information/functinality of a shortcut state changed event"
    }

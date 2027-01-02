"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutStateEvent
    target = ShortcutTarget()
    mothers = (ClassStateEvent, ShortcutEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "shortcutStateEvent",
        "event": "shortcut state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut state event",
        "classDescription": "class contained all basic information/functinality of a shortcut state event"
    }

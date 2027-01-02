"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutEvent
    target = ShortcutTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "shortcutEvent",
        "event": "shortcut event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut event",
        "classDescription": "class contained all basic information/functinality of all shortcut event of the core"
    }

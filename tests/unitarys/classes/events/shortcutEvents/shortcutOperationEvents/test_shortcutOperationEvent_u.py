"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutOperationEvents.shortcutOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutOperationEvent
    target = ShortcutTarget()
    mothers = (ShortcutEvent,)
    defaultValues = {
        "shortcutOperation": "",
        "eventType": "shortcutOperationEvent",
        "event": "shortcut operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut operation event",
        "classDescription": "class contained all basic information/functinality of all shortcut operation event of the core"
    }

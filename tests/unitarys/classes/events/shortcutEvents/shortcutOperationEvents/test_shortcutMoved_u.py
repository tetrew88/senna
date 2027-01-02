"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutOperationEvents.shortcutMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutMoved
    target = ShortcutTarget()
    mothers = (ShortcutOperationEvent,)
    defaultValues = {
        "shortcutOperation": "move",
        "eventType": "shortcutOperationEvent",
        "event": "shortcut moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut moved event",
        "classDescription": "class contained all basic information/functinality of a shortcut moved event"
    }

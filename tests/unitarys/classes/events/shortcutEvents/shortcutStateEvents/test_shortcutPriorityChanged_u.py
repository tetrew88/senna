"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutPriorityChanged
    target = ShortcutTarget()
    mothers = (ShortcutStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "shortcutStateEvent",
        "event": "shortcut priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut priority changed event",
        "classDescription": "class contained all basic information/functinality of a shortcut priority changed event"
    }

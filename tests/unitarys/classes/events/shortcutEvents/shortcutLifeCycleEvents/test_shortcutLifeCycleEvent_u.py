"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutLifeCycleEvent
    target = ShortcutTarget()
    mothers = (ClassLifeCycleEvent, ShortcutEvent)
    defaultValues = {
        "eventType": "shortcutLifeCycleEvent",
        "event": "shortcut life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut life cycle event",
        "classDescription": "class contained all basic information/functinality of a shortcut life cycle event"
    }

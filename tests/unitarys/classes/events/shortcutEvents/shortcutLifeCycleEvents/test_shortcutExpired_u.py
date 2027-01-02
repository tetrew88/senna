"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutExpired
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleEvent,)
    defaultValues = {
        "eventType": "shortcutLifeCycleEvent",
        "event": "shortcut expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut expired event",
        "classDescription": "class contained all basic information/functinality of a shortcut expired event"
    }

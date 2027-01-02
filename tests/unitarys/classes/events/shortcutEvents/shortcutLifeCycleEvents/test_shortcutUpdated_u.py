"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutUpdated
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleEvent,)
    defaultValues = {
        "eventType": "shortcutLifeCycleEvent",
        "event": "shortcut updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut updated event",
        "classDescription": "class contained all basic information/functinality of a shortcut updated event"
    }

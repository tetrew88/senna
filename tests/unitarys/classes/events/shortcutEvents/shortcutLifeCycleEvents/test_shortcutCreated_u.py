"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutCreated
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleEvent,)
    defaultValues = {
        "eventType": "shortcutLifeCycleEvent",
        "event": "shortcut created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut created event",
        "classDescription": "class contained all basic information/functinality of a shortcut created event"
    }

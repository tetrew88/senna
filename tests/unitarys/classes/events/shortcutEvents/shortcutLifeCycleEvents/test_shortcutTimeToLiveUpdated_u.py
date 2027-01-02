"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutTimeToLiveUpdated
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "shortcutLifeCycleEvent",
        "event": "shortcut time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut time to live updated event",
        "classDescription": "class contained all basic information/functinality of a shortcut time to live updated event"
    }

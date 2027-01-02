"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutTimeToLiveResetted
    target = ShortcutTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ShortcutTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "shortcutLifeCycleEvent",
        "event": "shortcut time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a shortcut time to live resetted event"
    }

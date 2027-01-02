"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutSaved
    target = ShortcutTarget()
    mothers = (ShortcutStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "shortcutStorageEvent",
        "event": "shortcut saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut saved event",
        "classDescription": "class contained all basic information/functinality of a shortcut saved event"
    }

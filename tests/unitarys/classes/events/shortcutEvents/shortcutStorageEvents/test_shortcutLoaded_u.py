"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutLoaded
    target = ShortcutTarget()
    mothers = (ShortcutStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "shortcutStorageEvent",
        "event": "shortcut loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut loaded event",
        "classDescription": "class contained all basic information/functinality of a shortcut loaded event"
    }

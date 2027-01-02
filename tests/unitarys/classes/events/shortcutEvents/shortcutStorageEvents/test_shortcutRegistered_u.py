"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutRegistered
    target = ShortcutTarget()
    mothers = (ShortcutStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "shortcutStorageEvent",
        "event": "shortcut registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut registered event",
        "classDescription": "class contained all basic information/functinality of a shortcut registered event"
    }

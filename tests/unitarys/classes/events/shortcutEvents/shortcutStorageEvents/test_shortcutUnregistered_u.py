"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutUnregistered
    target = ShortcutTarget()
    mothers = (ShortcutStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "shortcutStorageEvent",
        "event": "shortcut unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut unregistered event",
        "classDescription": "class contained all basic information/functinality of a shortcut unregistered event"
    }

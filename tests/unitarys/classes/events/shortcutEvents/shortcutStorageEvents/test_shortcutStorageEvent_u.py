"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutStorageEvent
    target = ShortcutTarget()
    mothers = (ClassStorageEvent, ShortcutEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "shortcutStorageEvent",
        "event": "shortcut storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut storage event",
        "classDescription": "class contained all basic information/functinality of a shortcut storage event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutMetadataEvent
    target = ShortcutTarget()
    mothers = (ClassMetadataEvent, ShortcutEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "shortcutMetadataEvent",
        "event": "shortcut metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut metadata event",
        "classDescription": "class contained all basic information/functinality of a shortcut metadata event"
    }

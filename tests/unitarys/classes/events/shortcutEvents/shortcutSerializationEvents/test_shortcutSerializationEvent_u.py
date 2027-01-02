"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutSerializationEvent
    target = ShortcutTarget()
    mothers = (ClassSerializationEvent, ShortcutEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "shortcutSerializationEvent",
        "event": "shortcut serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut serialization event",
        "classDescription": "class contained all basic information/functinality of a shortcut serialization event"
    }

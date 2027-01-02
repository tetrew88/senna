"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutSerialized
    target = ShortcutTarget()
    mothers = (ShortcutSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "shortcutSerializationEvent",
        "event": "shortcut serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut serialized event",
        "classDescription": "class contained all basic information/functinality of a shortcut serialized event"
    }

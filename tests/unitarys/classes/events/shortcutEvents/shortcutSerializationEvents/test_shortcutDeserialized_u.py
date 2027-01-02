"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutDeserialized
    target = ShortcutTarget()
    mothers = (ShortcutSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "shortcutSerializationEvent",
        "event": "shortcut deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut deserialized event",
        "classDescription": "class contained all basic information/functinality of a shortcut deserialized event"
    }

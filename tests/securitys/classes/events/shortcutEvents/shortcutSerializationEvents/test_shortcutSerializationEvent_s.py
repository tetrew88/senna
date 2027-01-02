"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutSerializationEvent
    target = ShortcutTarget()

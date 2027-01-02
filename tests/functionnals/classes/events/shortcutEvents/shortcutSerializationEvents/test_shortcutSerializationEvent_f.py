"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutSerializationEvent
    target = ShortcutTarget()

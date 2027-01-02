"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutSerialized
    target = ShortcutTarget()

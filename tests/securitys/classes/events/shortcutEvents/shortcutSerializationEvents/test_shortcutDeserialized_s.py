"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutDeserialized
    target = ShortcutTarget()

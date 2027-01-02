"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutSerializationEvents.shortcutDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutDeserialized
    target = ShortcutTarget()

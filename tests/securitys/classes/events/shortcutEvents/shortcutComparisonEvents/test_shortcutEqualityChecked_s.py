"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutEqualityChecked
    target = ShortcutTarget()

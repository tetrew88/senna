"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutDiffChecked
    target = ShortcutTarget()

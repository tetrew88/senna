"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutDiffChecked
    target = ShortcutTarget()

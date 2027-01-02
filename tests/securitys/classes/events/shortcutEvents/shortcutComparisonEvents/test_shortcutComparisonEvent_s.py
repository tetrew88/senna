"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutComparisonEvent
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutComparisonEvent
    target = ShortcutTarget()

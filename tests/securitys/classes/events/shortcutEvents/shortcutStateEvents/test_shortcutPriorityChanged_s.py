"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutPriorityChanged
    target = ShortcutTarget()

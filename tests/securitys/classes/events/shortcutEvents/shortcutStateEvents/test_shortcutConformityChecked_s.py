"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutConformityChecked
    target = ShortcutTarget()

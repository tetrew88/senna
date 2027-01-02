"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutUnlocked
    target = ShortcutTarget()

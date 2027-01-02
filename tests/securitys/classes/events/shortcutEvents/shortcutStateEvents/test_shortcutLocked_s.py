"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutLocked
    target = ShortcutTarget()

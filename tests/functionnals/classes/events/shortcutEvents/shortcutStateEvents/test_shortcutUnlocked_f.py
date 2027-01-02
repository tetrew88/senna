"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutUnlocked
    target = ShortcutTarget()

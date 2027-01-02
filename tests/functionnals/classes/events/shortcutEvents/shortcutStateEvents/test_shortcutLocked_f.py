"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutLocked
    target = ShortcutTarget()

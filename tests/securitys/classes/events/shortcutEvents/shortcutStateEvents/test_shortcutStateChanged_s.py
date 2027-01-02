"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutStateChanged
    target = ShortcutTarget()

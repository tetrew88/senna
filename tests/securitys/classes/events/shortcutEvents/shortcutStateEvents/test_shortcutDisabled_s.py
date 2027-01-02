"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutDisabled
    target = ShortcutTarget()

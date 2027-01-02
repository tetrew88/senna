"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutInspected
    target = ShortcutTarget()

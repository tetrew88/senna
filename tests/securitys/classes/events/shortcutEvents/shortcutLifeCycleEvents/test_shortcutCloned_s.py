"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutCloned
    target = ShortcutTarget()

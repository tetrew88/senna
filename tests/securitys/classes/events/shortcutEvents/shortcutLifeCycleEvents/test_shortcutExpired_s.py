"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutExpired
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutInitialized
    target = ShortcutTarget()

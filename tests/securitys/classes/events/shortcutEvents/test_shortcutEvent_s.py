"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutEvent
    target = ShortcutTarget()

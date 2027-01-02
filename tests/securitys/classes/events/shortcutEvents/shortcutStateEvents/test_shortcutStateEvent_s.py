"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutStateEvent
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutAccessEvent
    target = ShortcutTarget()

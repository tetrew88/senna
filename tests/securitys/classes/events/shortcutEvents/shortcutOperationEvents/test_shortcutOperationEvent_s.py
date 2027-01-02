"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutOperationEvents.shortcutOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutOperationEvent
    target = ShortcutTarget()

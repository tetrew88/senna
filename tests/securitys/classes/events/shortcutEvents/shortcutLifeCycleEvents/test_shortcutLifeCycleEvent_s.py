"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutLifeCycleEvent
    target = ShortcutTarget()

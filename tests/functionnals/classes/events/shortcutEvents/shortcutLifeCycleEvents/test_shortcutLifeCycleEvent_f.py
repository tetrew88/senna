"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutLifeCycleEvent
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutEvent
    target = ShortcutTarget()

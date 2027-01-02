"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutStateEvent
    target = ShortcutTarget()

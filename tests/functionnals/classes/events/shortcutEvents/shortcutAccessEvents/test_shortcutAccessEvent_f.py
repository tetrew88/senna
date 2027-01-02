"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutAccessEvent
    target = ShortcutTarget()

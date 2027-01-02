"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutPriorityChanged
    target = ShortcutTarget()

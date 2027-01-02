"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutStateChanged
    target = ShortcutTarget()

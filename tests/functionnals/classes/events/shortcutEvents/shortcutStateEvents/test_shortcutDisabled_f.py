"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutDisabled
    target = ShortcutTarget()

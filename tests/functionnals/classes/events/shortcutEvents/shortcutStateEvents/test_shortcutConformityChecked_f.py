"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutConformityChecked
    target = ShortcutTarget()

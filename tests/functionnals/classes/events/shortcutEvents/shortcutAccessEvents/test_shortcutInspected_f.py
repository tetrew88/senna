"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutInspected
    target = ShortcutTarget()

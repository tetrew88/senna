"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutCloned
    target = ShortcutTarget()

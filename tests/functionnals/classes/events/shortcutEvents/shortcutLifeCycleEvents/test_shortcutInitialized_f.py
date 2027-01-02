"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutInitialized
    target = ShortcutTarget()

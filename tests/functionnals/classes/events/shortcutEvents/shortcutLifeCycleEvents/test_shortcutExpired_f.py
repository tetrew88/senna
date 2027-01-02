"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutExpired
    target = ShortcutTarget()

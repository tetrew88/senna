"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutUpdated
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutCreated
    target = ShortcutTarget()

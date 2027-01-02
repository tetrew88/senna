"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutCreated
    target = ShortcutTarget()

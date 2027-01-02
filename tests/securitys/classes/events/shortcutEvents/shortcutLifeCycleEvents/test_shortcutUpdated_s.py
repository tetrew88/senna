"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutUpdated
    target = ShortcutTarget()

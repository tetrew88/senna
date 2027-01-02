"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutActivated
    target = ShortcutTarget()

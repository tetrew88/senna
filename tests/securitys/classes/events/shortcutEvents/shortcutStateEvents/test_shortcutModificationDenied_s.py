"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutModificationDenied
    target = ShortcutTarget()

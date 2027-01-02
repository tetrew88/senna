"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutSaved
    target = ShortcutTarget()

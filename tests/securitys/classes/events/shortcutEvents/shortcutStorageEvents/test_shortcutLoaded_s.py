"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutLoaded
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutRegistered
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutUnregistered
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutStorageEvent
    target = ShortcutTarget()

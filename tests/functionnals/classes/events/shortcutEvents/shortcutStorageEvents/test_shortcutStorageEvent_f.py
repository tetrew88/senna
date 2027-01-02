"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutStorageEvent
    target = ShortcutTarget()

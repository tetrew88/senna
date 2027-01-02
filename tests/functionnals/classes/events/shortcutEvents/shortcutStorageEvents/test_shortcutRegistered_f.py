"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutRegistered
    target = ShortcutTarget()

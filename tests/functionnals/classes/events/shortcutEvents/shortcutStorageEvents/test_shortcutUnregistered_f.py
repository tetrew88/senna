"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutUnregistered
    target = ShortcutTarget()

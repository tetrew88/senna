"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutLoaded
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStorageEvents.shortcutSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutSaved
    target = ShortcutTarget()

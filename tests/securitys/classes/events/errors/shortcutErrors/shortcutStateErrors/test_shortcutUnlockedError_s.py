"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutUnlockedError
    target = ShortcutTarget()

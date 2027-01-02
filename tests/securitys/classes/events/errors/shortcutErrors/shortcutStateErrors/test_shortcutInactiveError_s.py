"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutInactiveError
    target = ShortcutTarget()

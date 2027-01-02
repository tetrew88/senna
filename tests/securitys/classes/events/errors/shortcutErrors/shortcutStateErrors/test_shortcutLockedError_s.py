"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutLockedError
    target = ShortcutTarget()

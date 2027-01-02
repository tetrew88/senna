"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutStateError
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutError
    target = ShortcutTarget()

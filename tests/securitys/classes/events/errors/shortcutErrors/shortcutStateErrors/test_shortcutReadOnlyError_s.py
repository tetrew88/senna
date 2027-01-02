"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutReadOnlyError
    target = ShortcutTarget()

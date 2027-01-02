"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.shortcutComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutComparisonError
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.shortcutComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutComparisonError
    target = ShortcutTarget()

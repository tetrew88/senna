"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.incompatibleShortcutComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleShortcutComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleShortcutComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleShortcutComparison
    target = ShortcutTarget()

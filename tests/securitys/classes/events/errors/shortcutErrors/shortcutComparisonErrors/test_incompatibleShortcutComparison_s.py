"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.incompatibleShortcutComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleShortcutComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleShortcutComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleShortcutComparison
    target = ShortcutTarget()

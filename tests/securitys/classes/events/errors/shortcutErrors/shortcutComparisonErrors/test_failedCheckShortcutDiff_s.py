"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.failedCheckShortcutDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckShortcutDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckShortcutDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckShortcutDiff
    target = ShortcutTarget()

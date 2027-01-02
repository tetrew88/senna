"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.failedCheckShortcutDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckShortcutDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckShortcutDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckShortcutDiff
    target = ShortcutTarget()

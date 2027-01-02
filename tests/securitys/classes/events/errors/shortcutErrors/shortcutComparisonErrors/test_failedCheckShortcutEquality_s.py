"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.failedCheckShortcutEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckShortcutEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckShortcutEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckShortcutEquality
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.failedCheckShortcutEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckShortcutEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckShortcutEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckShortcutEquality
    target = ShortcutTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.failedCheckModDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModDiff
    target = ModTarget()

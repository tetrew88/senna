"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.failedCheckProcessDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessDiff
    target = ProcessTarget()

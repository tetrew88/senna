"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.failedCheckProcessEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessEquality
    target = ProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.failedCheckProcessEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessEquality
    target = ProcessTarget()

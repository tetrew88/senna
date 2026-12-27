"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.failedCheckProcessDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessDiff
    target = ProcessTarget()

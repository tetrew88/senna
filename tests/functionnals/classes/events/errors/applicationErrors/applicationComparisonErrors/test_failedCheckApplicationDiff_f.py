"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.failedCheckApplicationDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationDiff
    target = ApplicationTarget()

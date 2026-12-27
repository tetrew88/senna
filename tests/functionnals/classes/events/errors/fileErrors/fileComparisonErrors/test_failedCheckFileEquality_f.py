"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.failedCheckFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFileEquality
    target = FileTarget()

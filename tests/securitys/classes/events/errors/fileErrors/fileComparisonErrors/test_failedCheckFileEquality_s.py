"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.failedCheckFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileEquality
    target = FileTarget()

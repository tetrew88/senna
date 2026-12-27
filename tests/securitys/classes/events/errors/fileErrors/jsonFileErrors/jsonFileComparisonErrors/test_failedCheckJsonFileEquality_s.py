"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.failedCheckJsonFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileEquality
    target = JsonFileTarget()

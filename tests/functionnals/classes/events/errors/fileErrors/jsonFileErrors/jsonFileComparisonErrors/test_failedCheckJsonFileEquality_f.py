"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.failedCheckJsonFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonFileEquality
    target = JsonFileTarget()

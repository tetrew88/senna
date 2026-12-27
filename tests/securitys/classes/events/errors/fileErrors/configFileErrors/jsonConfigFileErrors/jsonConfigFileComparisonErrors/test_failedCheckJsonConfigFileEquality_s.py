"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.failedCheckJsonConfigFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileEquality
    target = JsonConfigFileTarget()

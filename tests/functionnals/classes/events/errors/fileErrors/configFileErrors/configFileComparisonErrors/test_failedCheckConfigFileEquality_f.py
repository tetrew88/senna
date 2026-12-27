"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.failedCheckConfigFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckConfigFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckConfigFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckConfigFileEquality
    target = ConfigFileTarget()

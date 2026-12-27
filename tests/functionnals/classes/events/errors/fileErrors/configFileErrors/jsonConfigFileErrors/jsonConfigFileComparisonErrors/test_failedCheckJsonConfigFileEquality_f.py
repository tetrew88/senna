"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.failedCheckJsonConfigFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonConfigFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonConfigFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonConfigFileEquality
    target = JsonConfigFileTarget()

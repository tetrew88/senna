"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.failedCheckBytesConfigFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileEquality
    target = BytesConfigFileTarget()

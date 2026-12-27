"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.failedCheckBytesConfigFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesConfigFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesConfigFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesConfigFileEquality
    target = BytesConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.failedCheckConfigFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileDiff
    target = ConfigFileTarget()

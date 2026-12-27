"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.failedCheckConfigFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckConfigFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckConfigFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckConfigFileDiff
    target = ConfigFileTarget()

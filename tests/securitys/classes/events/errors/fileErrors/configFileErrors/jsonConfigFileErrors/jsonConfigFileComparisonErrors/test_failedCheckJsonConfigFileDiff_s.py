"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.failedCheckJsonConfigFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileDiff
    target = JsonConfigFileTarget()

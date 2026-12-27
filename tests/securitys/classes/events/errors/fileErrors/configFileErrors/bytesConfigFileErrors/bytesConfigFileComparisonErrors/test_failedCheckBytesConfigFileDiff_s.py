"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.failedCheckBytesConfigFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileDiff
    target = BytesConfigFileTarget()

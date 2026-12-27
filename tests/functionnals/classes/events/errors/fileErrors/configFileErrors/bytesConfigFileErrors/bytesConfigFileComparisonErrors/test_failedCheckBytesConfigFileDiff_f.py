"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.failedCheckBytesConfigFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesConfigFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesConfigFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesConfigFileDiff
    target = BytesConfigFileTarget()

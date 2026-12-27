"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileCompleteness_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileCompleteness

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileCompleteness
    target = BytesConfigFileTarget()

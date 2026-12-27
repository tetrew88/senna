"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedAnalyzeBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeBytesConfigFile
    target = BytesConfigFileTarget()

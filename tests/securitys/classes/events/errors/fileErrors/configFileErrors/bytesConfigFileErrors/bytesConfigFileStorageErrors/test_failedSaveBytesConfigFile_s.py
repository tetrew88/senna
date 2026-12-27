"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedSaveBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveBytesConfigFile
    target = BytesConfigFileTarget()

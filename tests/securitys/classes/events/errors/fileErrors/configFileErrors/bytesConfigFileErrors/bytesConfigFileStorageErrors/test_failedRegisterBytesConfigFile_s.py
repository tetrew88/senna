"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedRegisterBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterBytesConfigFile
    target = BytesConfigFileTarget()

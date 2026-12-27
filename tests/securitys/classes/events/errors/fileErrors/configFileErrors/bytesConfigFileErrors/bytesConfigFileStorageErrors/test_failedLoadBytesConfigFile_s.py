"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedLoadBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadBytesConfigFile
    target = BytesConfigFileTarget()

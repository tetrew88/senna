"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedUnregisterBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterBytesConfigFile
    target = BytesConfigFileTarget()

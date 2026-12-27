"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedWriteEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteEncryptedConfigFile
    target = EncryptedConfigFileTarget()

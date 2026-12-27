"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedAppendEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendEncryptedConfigFile
    target = EncryptedConfigFileTarget()

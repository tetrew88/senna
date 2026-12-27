"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedRegisterEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterEncryptedConfigFile
    target = EncryptedConfigFileTarget()

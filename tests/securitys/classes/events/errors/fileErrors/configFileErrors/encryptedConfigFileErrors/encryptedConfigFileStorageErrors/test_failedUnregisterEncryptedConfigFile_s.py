"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedUnregisterEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterEncryptedConfigFile
    target = EncryptedConfigFileTarget()

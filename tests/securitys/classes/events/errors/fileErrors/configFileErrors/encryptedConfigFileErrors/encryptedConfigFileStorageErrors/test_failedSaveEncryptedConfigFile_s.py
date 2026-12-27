"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedSaveEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveEncryptedConfigFile
    target = EncryptedConfigFileTarget()

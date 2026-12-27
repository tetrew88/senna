"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedSaveEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveEncryptedConfigFile
    target = EncryptedConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedRegisterEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterEncryptedConfigFile
    target = EncryptedConfigFileTarget()

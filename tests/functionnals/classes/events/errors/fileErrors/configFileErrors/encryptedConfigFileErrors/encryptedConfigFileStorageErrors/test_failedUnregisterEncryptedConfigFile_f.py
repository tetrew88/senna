"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedUnregisterEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterEncryptedConfigFile
    target = EncryptedConfigFileTarget()

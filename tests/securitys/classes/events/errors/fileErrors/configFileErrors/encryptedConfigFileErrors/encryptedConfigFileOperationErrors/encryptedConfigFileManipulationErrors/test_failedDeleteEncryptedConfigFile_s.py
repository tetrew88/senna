"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedDeleteEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteEncryptedConfigFile
    target = EncryptedConfigFileTarget()

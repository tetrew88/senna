"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedCopyEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyEncryptedConfigFile
    target = EncryptedConfigFileTarget()

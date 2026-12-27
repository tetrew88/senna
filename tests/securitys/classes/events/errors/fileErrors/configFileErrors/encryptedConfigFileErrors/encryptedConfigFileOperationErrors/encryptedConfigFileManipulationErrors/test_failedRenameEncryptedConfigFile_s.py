"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedRenameEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameEncryptedConfigFile
    target = EncryptedConfigFileTarget()

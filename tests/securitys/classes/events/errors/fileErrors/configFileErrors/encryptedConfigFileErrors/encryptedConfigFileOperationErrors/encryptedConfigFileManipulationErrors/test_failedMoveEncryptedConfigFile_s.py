"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedMoveEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveEncryptedConfigFile
    target = EncryptedConfigFileTarget()

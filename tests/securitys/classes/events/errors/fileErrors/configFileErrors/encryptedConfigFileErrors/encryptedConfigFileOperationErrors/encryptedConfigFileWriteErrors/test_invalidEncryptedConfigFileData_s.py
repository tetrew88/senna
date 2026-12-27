"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.invalidEncryptedConfigFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedConfigFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedConfigFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedConfigFileData
    target = EncryptedConfigFileTarget()

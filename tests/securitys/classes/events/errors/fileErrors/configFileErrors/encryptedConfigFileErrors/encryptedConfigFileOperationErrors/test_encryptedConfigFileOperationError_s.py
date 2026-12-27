"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileOperationError
    target = EncryptedConfigFileTarget()

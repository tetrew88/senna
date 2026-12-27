"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.encryptedConfigFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileStorageError
    target = EncryptedConfigFileTarget()

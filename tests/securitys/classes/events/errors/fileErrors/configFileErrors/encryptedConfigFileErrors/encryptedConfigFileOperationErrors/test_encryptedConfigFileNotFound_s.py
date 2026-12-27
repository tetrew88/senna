"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileNotFound
    target = EncryptedConfigFileTarget()

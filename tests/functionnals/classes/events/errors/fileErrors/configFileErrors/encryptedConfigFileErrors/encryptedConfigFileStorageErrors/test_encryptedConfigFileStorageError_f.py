"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.encryptedConfigFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileStorageError
    target = EncryptedConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.encryptedConfigFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileWriteError
    target = EncryptedConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedUpdateEncryptedConfigFileContent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedConfigFileContent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedConfigFileContent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedConfigFileContent
    target = EncryptedConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedConfigFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedConfigFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedConfigFileSize
    target = EncryptedConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedConfigFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedConfigFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedConfigFileRealPath
    target = EncryptedConfigFileTarget()

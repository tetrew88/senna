"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedConfigFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedConfigFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedConfigFilePath
    target = EncryptedConfigFileTarget()

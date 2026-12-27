"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedConfigFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedConfigFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedConfigFileBaseName
    target = EncryptedConfigFileTarget()

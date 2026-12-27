"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedConfigFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedConfigFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedConfigFilePermissions
    target = EncryptedConfigFileTarget()

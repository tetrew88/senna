"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedConfigFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedConfigFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedConfigFileName
    target = EncryptedConfigFileTarget()

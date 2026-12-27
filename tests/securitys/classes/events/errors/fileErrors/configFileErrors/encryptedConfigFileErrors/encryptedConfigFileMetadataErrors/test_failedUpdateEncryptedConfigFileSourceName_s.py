"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedConfigFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedConfigFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedConfigFileSourceName
    target = EncryptedConfigFileTarget()

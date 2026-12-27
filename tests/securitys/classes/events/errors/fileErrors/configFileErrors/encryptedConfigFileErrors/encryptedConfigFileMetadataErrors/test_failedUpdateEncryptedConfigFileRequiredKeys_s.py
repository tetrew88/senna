"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedConfigFileRequiredKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedConfigFileRequiredKeys
    target = EncryptedConfigFileTarget()

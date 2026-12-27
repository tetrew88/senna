"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedConfigFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedConfigFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedConfigFileIdentity
    target = EncryptedConfigFileTarget()

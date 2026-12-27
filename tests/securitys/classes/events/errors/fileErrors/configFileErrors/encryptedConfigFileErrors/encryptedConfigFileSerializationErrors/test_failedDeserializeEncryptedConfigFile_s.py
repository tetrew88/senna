"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.failedDeserializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()

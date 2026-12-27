"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.failedSerializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()

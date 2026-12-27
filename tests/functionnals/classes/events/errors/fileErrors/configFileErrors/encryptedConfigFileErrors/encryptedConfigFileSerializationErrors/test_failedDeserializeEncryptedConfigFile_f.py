"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.failedDeserializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()

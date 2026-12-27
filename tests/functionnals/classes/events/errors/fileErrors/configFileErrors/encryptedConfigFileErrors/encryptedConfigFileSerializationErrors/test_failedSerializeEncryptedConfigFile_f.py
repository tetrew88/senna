"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.failedSerializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()

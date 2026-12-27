"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.encryptedConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileSerializationError
    target = EncryptedConfigFileTarget()

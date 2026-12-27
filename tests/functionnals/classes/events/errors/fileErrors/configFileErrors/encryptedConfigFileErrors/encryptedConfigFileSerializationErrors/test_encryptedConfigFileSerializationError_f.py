"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.encryptedConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileSerializationError
    target = EncryptedConfigFileTarget()

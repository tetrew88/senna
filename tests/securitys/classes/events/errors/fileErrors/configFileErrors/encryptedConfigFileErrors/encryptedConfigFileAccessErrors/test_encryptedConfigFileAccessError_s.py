"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileAccessError
    target = EncryptedConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileUnlockedError
    target = EncryptedConfigFileTarget()

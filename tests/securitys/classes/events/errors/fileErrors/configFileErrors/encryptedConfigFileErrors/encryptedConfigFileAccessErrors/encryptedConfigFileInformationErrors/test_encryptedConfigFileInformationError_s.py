"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.encryptedConfigFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileInformationError
    target = EncryptedConfigFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileInactiveError
    target = EncryptedConfigFileTarget()

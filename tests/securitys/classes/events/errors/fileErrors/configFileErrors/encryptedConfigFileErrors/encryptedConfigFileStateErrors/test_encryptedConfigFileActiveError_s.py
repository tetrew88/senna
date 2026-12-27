"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileActiveError
    target = EncryptedConfigFileTarget()

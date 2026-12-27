"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileStateError
    target = EncryptedConfigFileTarget()

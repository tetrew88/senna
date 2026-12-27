"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileReadOnlyError
    target = EncryptedConfigFileTarget()

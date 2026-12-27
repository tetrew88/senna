"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFilePriorityError
    target = EncryptedConfigFileTarget()

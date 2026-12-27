"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.encryptedConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileManipulationError
    target = EncryptedConfigFileTarget()

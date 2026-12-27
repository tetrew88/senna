"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.encryptedConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileManipulationError
    target = EncryptedConfigFileTarget()

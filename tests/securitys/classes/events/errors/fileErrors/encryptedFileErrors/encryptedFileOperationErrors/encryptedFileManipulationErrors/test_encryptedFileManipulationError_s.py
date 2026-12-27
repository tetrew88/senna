"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.encryptedFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileManipulationError
    target = EncryptedFileTarget()

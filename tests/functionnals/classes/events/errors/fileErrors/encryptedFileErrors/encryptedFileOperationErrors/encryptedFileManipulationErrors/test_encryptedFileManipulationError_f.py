"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.encryptedFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileManipulationError
    target = EncryptedFileTarget()

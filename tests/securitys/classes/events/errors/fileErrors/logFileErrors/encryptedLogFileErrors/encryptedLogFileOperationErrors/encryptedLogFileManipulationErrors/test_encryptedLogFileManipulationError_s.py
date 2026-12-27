"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.encryptedLogFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileManipulationError
    target = EncryptedLogFileTarget()

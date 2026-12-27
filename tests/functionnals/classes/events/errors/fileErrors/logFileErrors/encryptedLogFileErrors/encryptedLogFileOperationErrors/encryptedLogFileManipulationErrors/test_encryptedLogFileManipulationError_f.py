"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.encryptedLogFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileManipulationError
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileOperationError
    target = EncryptedLogFileTarget()

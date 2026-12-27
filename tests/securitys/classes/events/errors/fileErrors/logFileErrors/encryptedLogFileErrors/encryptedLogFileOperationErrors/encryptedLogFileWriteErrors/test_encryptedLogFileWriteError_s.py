"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.encryptedLogFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileWriteError
    target = EncryptedLogFileTarget()

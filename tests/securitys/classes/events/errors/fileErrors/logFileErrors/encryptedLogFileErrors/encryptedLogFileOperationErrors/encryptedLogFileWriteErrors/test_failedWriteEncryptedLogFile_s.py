"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.failedWriteEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteEncryptedLogFile
    target = EncryptedLogFileTarget()

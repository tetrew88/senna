"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.failedAppendEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendEncryptedLogFile
    target = EncryptedLogFileTarget()

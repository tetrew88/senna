"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedLockEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedUnlockEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockEncryptedLogFile
    target = EncryptedLogFileTarget()

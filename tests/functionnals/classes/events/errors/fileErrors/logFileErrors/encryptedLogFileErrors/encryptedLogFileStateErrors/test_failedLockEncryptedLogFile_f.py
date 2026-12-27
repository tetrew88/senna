"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedLockEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockEncryptedLogFile
    target = EncryptedLogFileTarget()

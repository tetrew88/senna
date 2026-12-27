"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedUnlockEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedDisableEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedRegisterEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedUnregisterEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterEncryptedLogFile
    target = EncryptedLogFileTarget()

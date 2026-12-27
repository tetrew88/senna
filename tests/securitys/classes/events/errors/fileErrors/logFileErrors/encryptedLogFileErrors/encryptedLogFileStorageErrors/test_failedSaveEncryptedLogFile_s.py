"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedSaveEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveEncryptedLogFile
    target = EncryptedLogFileTarget()

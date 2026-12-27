"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedDeleteEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteEncryptedLogFile
    target = EncryptedLogFileTarget()

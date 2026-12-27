"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedCopyEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedRotateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRotateEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRotateEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRotateEncryptedLogFile
    target = EncryptedLogFileTarget()

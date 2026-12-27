"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedMoveEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveEncryptedLogFile
    target = EncryptedLogFileTarget()

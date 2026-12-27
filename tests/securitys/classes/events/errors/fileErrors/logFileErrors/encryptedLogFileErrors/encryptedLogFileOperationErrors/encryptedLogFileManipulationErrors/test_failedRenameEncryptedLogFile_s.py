"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedRenameEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedAnalyzeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeEncryptedLogFile
    target = EncryptedLogFileTarget()

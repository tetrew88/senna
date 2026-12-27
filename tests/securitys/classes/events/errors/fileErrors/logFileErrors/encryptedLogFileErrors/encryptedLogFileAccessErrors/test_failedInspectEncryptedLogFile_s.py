"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedInspectEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedReadEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadEncryptedLogFile
    target = EncryptedLogFileTarget()

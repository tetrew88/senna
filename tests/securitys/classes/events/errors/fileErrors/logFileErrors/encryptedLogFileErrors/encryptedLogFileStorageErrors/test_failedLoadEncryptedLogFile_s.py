"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedLoadEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadEncryptedLogFile
    target = EncryptedLogFileTarget()

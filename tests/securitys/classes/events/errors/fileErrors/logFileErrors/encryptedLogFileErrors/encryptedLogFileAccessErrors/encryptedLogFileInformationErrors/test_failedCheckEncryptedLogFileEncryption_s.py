"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileEncryption import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileEncryption_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileEncryption

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileEncryption
    target = EncryptedLogFileTarget()

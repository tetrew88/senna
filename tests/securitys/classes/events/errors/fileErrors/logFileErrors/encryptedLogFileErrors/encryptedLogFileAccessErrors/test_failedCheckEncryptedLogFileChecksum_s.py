"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedCheckEncryptedLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()

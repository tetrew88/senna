"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileWritability
    target = EncryptedLogFileTarget()

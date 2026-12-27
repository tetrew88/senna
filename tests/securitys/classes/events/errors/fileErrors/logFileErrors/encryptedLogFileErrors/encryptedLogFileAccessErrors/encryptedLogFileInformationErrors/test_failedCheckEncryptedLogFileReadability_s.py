"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileReadability
    target = EncryptedLogFileTarget()

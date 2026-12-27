"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.failedCheckEncryptedLogFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileEquality
    target = EncryptedLogFileTarget()

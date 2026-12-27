"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.failedCheckEncryptedLogFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedLogFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedLogFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedLogFileEquality
    target = EncryptedLogFileTarget()

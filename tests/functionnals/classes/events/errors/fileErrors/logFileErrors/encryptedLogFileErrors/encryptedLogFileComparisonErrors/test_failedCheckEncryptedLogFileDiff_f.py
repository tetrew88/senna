"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.failedCheckEncryptedLogFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedLogFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedLogFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedLogFileDiff
    target = EncryptedLogFileTarget()

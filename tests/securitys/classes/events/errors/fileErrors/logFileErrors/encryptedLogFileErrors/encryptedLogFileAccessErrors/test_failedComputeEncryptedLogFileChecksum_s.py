"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedComputeEncryptedLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeEncryptedLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeEncryptedLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()

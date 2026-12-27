"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedCheckEncryptedLogFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedLogFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedLogFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()

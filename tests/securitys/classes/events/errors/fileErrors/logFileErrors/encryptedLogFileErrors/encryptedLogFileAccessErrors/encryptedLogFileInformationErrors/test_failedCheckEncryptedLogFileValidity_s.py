"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileValidity
    target = EncryptedLogFileTarget()

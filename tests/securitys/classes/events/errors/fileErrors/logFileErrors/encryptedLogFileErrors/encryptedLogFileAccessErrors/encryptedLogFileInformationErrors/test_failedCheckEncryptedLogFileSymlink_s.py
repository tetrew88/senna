"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileSymlink
    target = EncryptedLogFileTarget()

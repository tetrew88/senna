"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedChangeEncryptedLogFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEncryptedLogFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEncryptedLogFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEncryptedLogFilePriority
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedChangeEncryptedLogFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEncryptedLogFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEncryptedLogFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEncryptedLogFileState
    target = EncryptedLogFileTarget()

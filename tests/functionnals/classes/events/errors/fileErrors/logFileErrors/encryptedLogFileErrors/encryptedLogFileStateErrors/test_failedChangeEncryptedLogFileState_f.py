"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedChangeEncryptedLogFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEncryptedLogFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEncryptedLogFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEncryptedLogFileState
    target = EncryptedLogFileTarget()

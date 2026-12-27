"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedActivateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateEncryptedLogFile
    target = EncryptedLogFileTarget()

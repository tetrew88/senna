"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedActivateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedDisableEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableEncryptedLogFile
    target = EncryptedLogFileTarget()

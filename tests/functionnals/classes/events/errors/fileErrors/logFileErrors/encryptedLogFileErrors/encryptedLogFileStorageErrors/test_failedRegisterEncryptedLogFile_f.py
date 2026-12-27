"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedRegisterEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterEncryptedLogFile
    target = EncryptedLogFileTarget()

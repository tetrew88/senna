"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedUnregisterEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterEncryptedLogFile
    target = EncryptedLogFileTarget()

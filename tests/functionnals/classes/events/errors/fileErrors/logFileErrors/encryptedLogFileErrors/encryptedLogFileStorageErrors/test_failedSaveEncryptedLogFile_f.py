"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedSaveEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedLoadEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedUpdateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedLogFile
    target = EncryptedLogFileTarget()

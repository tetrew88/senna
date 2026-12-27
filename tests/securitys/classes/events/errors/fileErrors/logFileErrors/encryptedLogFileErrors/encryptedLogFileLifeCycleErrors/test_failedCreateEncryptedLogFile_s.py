"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedCreateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateEncryptedLogFile
    target = EncryptedLogFileTarget()

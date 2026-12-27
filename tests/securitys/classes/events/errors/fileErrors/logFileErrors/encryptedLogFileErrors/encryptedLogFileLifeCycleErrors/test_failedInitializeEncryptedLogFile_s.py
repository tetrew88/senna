"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedInitializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeEncryptedLogFile
    target = EncryptedLogFileTarget()

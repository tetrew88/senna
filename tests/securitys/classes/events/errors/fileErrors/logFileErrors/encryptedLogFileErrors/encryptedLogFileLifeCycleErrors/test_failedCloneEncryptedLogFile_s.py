"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedCloneEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneEncryptedLogFile
    target = EncryptedLogFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedCloneEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneEncryptedLogFile
    target = EncryptedLogFileTarget()

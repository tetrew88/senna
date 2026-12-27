"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedCreateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateEncryptedLogFile
    target = EncryptedLogFileTarget()

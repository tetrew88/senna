"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedUpdateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedLogFile
    target = EncryptedLogFileTarget()

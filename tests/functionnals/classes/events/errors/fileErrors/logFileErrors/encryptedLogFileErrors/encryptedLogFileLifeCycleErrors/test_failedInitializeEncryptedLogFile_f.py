"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedInitializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeEncryptedLogFile
    target = EncryptedLogFileTarget()

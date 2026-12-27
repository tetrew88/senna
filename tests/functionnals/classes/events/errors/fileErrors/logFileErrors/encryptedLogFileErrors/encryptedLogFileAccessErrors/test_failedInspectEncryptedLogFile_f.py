"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedInspectEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectEncryptedLogFile
    target = EncryptedLogFileTarget()

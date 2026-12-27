"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileSize
    target = EncryptedLogFileTarget()

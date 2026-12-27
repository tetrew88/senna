"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileAccessDatetime
    target = EncryptedLogFileTarget()

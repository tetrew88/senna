"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileCreationDatetime
    target = EncryptedLogFileTarget()

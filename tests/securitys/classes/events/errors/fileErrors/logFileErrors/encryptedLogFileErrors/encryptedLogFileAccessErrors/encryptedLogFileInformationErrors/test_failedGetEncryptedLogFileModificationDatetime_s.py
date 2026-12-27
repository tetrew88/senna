"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileModificationDatetime
    target = EncryptedLogFileTarget()

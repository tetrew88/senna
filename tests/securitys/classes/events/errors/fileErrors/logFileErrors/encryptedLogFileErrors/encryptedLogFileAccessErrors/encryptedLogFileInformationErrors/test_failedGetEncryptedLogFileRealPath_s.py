"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileRealPath
    target = EncryptedLogFileTarget()

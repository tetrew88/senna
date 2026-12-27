"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFilePath
    target = EncryptedLogFileTarget()

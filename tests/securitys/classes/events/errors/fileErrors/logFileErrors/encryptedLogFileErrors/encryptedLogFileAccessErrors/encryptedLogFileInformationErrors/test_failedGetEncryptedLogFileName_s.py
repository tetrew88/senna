"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileName
    target = EncryptedLogFileTarget()

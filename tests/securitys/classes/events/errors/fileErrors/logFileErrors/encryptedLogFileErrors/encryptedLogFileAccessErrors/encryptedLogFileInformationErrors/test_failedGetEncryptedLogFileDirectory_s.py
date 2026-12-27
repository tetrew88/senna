"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileDirectory
    target = EncryptedLogFileTarget()

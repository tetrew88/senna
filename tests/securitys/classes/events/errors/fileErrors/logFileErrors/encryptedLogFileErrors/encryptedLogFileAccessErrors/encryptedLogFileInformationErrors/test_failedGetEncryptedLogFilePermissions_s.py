"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFilePermissions
    target = EncryptedLogFileTarget()

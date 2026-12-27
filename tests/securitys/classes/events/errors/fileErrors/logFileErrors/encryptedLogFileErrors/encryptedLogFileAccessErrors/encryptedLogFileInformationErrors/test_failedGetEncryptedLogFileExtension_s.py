"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileExtension
    target = EncryptedLogFileTarget()

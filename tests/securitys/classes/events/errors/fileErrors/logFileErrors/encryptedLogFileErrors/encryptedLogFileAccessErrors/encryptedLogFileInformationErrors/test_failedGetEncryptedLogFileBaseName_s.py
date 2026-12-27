"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedLogFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedLogFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedLogFileBaseName
    target = EncryptedLogFileTarget()

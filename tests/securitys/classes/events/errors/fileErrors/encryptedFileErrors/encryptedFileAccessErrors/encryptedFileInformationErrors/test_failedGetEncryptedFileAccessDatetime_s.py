"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileAccessDatetime
    target = EncryptedFileTarget()

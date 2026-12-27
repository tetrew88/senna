"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileCreationDatetime
    target = EncryptedFileTarget()

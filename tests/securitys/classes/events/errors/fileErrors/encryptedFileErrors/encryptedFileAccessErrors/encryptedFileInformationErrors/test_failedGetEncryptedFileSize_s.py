"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileSize
    target = EncryptedFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileRealPath
    target = EncryptedFileTarget()

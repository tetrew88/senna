"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedReadEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadEncryptedFile
    target = EncryptedFileTarget()

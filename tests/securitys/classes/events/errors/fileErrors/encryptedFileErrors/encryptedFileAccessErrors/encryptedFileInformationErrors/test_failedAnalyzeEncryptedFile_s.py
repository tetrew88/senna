"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedAnalyzeEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeEncryptedFile
    target = EncryptedFileTarget()

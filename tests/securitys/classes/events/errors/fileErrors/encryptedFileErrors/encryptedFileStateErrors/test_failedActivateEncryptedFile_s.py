"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedActivateEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateEncryptedFile
    target = EncryptedFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedUpdateEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedFile
    target = EncryptedFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedCloneEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneEncryptedFile
    target = EncryptedFileTarget()

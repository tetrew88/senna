"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedCreateEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateEncryptedFile
    target = EncryptedFileTarget()

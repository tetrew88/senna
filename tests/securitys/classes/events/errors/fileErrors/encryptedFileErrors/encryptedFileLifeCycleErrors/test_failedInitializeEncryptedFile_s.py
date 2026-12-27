"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedInitializeEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeEncryptedFile
    target = EncryptedFileTarget()

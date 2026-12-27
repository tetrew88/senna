"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedInitializeEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeEncryptedFile
    target = EncryptedFileTarget()

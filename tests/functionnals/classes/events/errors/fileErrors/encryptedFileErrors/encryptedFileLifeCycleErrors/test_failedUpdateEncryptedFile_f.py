"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedUpdateEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFile
    target = EncryptedFileTarget()

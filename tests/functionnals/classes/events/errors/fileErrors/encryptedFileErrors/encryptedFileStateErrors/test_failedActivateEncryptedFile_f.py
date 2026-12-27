"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedActivateEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateEncryptedFile
    target = EncryptedFileTarget()

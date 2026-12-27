"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedInspectEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectEncryptedFile
    target = EncryptedFileTarget()

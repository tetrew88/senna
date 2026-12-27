"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFileExtraData
    target = EncryptedFileTarget()

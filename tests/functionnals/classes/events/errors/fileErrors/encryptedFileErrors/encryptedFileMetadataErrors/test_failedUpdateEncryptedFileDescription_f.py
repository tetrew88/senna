"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFileDescription
    target = EncryptedFileTarget()

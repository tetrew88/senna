"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFileSourceName
    target = EncryptedFileTarget()

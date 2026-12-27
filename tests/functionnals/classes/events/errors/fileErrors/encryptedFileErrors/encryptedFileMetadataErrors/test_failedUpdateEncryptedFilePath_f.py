"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFilePath
    target = EncryptedFileTarget()

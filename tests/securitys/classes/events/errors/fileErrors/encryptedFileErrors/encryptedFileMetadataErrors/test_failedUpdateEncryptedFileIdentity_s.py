"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedFileIdentity
    target = EncryptedFileTarget()

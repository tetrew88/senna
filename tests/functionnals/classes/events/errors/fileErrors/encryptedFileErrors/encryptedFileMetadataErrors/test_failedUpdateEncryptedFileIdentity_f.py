"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFileIdentity
    target = EncryptedFileTarget()

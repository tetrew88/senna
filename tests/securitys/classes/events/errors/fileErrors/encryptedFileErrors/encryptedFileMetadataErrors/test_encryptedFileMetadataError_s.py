"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.encryptedFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileMetadataError
    target = EncryptedFileTarget()

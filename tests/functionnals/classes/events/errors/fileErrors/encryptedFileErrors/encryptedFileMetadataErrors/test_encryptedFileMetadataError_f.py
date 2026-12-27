"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.encryptedFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileMetadataError
    target = EncryptedFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.encryptedLogFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileMetadataError
    target = EncryptedLogFileTarget()

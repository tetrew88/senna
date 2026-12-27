"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.encryptedLogFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileMetadataError
    target = EncryptedLogFileTarget()

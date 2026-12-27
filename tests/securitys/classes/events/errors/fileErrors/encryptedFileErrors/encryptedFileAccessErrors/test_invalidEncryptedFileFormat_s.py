"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.invalidEncryptedFileFormat import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedFileFormat_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedFileFormat

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedFileFormat
    target = EncryptedFileTarget()

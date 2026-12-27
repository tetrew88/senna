"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.invalidEncryptedFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedFileChecksum
    target = EncryptedFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.invalidEncryptedFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidEncryptedFileChecksum
    target = EncryptedFileTarget()

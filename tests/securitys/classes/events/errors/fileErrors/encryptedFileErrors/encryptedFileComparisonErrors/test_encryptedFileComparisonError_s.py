"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.encryptedFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileComparisonError
    target = EncryptedFileTarget()

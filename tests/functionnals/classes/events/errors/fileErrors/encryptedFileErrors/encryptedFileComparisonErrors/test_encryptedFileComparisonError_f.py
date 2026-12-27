"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.encryptedFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileComparisonError
    target = EncryptedFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.incompatibleEncryptedFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleEncryptedFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleEncryptedFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleEncryptedFileComparison
    target = EncryptedFileTarget()

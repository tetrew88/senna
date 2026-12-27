"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.incompatibleEncryptedFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleEncryptedFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleEncryptedFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleEncryptedFileComparison
    target = EncryptedFileTarget()

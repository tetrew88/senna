"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.incompatibleEncryptedLogFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleEncryptedLogFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleEncryptedLogFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleEncryptedLogFileComparison
    target = EncryptedLogFileTarget()

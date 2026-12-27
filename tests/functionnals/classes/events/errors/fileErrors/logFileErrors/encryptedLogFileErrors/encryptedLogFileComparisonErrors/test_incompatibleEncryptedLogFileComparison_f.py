"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.incompatibleEncryptedLogFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleEncryptedLogFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleEncryptedLogFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleEncryptedLogFileComparison
    target = EncryptedLogFileTarget()

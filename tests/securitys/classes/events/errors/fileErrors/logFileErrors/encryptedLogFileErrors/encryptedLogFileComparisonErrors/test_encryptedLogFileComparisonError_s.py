"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.encryptedLogFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileComparisonError
    target = EncryptedLogFileTarget()

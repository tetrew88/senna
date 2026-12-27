"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.encryptedLogFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileComparisonError
    target = EncryptedLogFileTarget()

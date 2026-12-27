"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.encryptedConfigFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileComparisonError
    target = EncryptedConfigFileTarget()

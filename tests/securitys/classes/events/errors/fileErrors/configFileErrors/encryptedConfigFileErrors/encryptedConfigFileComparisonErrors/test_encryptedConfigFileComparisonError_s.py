"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.encryptedConfigFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileComparisonError
    target = EncryptedConfigFileTarget()

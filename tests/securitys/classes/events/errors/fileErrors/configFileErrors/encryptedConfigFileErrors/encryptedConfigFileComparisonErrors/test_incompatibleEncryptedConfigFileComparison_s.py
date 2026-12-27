"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.incompatibleEncryptedConfigFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleEncryptedConfigFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleEncryptedConfigFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleEncryptedConfigFileComparison
    target = EncryptedConfigFileTarget()

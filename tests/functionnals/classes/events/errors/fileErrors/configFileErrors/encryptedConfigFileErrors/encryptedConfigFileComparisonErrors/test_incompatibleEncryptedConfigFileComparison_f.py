"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.incompatibleEncryptedConfigFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleEncryptedConfigFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleEncryptedConfigFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleEncryptedConfigFileComparison
    target = EncryptedConfigFileTarget()

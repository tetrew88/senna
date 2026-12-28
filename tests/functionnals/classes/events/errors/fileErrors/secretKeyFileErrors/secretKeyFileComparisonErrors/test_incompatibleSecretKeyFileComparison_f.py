"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.incompatibleSecretKeyFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSecretKeyFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSecretKeyFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSecretKeyFileComparison
    target = SecretKeyFileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.incompatibleSecretKeyFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSecretKeyFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSecretKeyFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSecretKeyFileComparison
    target = SecretKeyFileTarget()

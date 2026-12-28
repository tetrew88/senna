"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.incompatibleSecretKeyComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSecretKeyComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSecretKeyComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSecretKeyComparison
    target = SecretKeyTarget()

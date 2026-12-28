"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.incompatibleSecretKeyComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSecretKeyComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSecretKeyComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSecretKeyComparison
    target = SecretKeyTarget()

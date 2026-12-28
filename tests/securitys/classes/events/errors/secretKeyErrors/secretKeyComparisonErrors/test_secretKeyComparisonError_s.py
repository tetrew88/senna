"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.secretKeyComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyComparisonError
    target = SecretKeyTarget()

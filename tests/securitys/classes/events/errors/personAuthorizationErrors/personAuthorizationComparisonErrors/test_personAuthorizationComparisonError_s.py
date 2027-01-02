"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.personAuthorizationComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationComparisonError
    target = PersonAuthorizationTarget()

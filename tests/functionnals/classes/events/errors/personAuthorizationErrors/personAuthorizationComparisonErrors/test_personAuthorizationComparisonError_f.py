"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.personAuthorizationComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationComparisonError
    target = PersonAuthorizationTarget()

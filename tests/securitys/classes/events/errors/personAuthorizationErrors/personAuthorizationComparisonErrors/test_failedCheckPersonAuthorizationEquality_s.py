"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.failedCheckPersonAuthorizationEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonAuthorizationEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonAuthorizationEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonAuthorizationEquality
    target = PersonAuthorizationTarget()

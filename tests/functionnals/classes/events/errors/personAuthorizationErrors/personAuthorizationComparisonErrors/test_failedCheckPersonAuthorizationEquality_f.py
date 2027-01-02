"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.failedCheckPersonAuthorizationEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAuthorizationEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAuthorizationEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAuthorizationEquality
    target = PersonAuthorizationTarget()

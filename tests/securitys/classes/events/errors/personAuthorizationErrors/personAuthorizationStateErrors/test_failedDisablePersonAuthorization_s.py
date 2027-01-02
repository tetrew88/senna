"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedDisablePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisablePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisablePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisablePersonAuthorization
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedActivatePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivatePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivatePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivatePersonAuthorization
    target = PersonAuthorizationTarget()

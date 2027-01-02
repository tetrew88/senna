"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedUnlockPersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockPersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockPersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockPersonAuthorization
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedChangePersonAuthorizationState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonAuthorizationState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonAuthorizationState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonAuthorizationState
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedChangePersonAuthorizationState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonAuthorizationState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonAuthorizationState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonAuthorizationState
    target = PersonAuthorizationTarget()

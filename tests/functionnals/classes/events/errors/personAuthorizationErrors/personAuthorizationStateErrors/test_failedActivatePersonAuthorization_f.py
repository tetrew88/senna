"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedActivatePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivatePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivatePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivatePersonAuthorization
    target = PersonAuthorizationTarget()

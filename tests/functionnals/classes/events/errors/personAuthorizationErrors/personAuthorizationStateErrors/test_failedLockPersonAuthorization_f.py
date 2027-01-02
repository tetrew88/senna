"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedLockPersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockPersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockPersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockPersonAuthorization
    target = PersonAuthorizationTarget()

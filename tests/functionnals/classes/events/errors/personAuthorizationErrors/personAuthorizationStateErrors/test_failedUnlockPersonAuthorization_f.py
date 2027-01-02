"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedUnlockPersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockPersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockPersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockPersonAuthorization
    target = PersonAuthorizationTarget()

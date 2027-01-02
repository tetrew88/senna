"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedDisablePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisablePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisablePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisablePersonAuthorization
    target = PersonAuthorizationTarget()

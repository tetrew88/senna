"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedInitializePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializePersonAuthorization
    target = PersonAuthorizationTarget()

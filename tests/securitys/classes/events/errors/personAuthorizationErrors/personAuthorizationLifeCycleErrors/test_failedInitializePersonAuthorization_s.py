"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedInitializePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializePersonAuthorization
    target = PersonAuthorizationTarget()

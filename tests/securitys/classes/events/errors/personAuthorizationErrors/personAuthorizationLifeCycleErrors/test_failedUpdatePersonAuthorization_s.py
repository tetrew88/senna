"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedUpdatePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAuthorization
    target = PersonAuthorizationTarget()

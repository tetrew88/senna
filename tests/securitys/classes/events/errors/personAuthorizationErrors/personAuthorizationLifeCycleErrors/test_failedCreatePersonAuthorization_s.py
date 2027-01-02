"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedCreatePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreatePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreatePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreatePersonAuthorization
    target = PersonAuthorizationTarget()

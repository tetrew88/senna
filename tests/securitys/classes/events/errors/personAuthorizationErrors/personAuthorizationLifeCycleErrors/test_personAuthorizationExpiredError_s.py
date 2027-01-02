"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.personAuthorizationExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationExpiredError
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.personAuthorizationLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationLifeCycleError
    target = PersonAuthorizationTarget()

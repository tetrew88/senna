"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationOperationError
    target = PersonAuthorizationTarget()

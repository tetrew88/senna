"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationNotFound
    target = PersonAuthorizationTarget()

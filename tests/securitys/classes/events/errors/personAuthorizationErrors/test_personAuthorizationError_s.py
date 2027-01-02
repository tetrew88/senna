"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationError
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationStateError
    target = PersonAuthorizationTarget()

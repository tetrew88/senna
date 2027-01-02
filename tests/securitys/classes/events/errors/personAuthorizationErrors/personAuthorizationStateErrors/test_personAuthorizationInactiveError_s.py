"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationInactiveError
    target = PersonAuthorizationTarget()

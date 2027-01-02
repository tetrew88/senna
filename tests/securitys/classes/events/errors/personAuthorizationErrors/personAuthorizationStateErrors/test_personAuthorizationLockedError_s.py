"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationLockedError
    target = PersonAuthorizationTarget()

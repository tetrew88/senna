"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationUnlockedError
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationActiveError
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationPriorityError
    target = PersonAuthorizationTarget()

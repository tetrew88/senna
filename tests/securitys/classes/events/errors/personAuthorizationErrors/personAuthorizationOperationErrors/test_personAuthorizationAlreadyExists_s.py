"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationAlreadyExists
    target = PersonAuthorizationTarget()

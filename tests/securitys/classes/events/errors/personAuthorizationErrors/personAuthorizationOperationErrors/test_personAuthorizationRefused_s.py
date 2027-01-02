"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationRefused
    target = PersonAuthorizationTarget()

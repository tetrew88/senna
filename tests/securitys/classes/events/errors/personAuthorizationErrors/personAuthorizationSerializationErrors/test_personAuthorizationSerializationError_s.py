"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.personAuthorizationSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationSerializationError
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.personAuthorizationSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationSerializationError
    target = PersonAuthorizationTarget()

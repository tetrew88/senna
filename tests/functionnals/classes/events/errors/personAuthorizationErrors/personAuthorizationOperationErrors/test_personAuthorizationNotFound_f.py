"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationNotFound
    target = PersonAuthorizationTarget()

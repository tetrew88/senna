"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationOperationError
    target = PersonAuthorizationTarget()

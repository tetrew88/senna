"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationError
    target = PersonAuthorizationTarget()

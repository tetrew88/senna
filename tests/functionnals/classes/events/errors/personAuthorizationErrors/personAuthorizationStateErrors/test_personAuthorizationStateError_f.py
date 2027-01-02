"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationStateError
    target = PersonAuthorizationTarget()

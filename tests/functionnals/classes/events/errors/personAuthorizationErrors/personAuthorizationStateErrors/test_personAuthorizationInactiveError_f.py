"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationInactiveError
    target = PersonAuthorizationTarget()

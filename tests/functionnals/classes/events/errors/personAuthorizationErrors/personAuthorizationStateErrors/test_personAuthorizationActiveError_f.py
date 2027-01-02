"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationActiveError
    target = PersonAuthorizationTarget()

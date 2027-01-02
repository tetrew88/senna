"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationUnlockedError
    target = PersonAuthorizationTarget()

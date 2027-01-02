"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationLockedError
    target = PersonAuthorizationTarget()

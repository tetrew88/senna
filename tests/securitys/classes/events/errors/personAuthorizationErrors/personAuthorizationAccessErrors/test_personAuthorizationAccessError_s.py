"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.personAuthorizationAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationAccessError
    target = PersonAuthorizationTarget()

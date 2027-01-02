"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.personAuthorizationAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationAccessDenied
    target = PersonAuthorizationTarget()

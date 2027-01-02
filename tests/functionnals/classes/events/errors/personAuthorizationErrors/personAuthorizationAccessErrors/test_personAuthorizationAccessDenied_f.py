"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.personAuthorizationAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationAccessDenied
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.personAuthorizationAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationAccessError
    target = PersonAuthorizationTarget()

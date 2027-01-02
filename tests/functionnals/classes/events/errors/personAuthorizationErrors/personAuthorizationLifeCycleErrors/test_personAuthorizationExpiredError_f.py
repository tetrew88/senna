"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.personAuthorizationExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationExpiredError
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.personAuthorizationLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationLifeCycleError
    target = PersonAuthorizationTarget()

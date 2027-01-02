"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationPriorityError
    target = PersonAuthorizationTarget()

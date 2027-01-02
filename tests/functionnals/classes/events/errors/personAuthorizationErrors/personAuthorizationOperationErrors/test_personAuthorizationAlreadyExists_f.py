"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationAlreadyExists
    target = PersonAuthorizationTarget()

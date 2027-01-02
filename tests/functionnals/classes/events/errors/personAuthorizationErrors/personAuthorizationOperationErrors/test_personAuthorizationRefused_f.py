"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationRefused
    target = PersonAuthorizationTarget()

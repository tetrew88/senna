"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationReadOnlyError
    target = PersonAuthorizationTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.personAuthorizationStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationStorageError
    target = PersonAuthorizationTarget()

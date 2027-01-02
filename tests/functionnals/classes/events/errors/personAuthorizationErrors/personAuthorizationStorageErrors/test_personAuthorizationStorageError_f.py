"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.personAuthorizationStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationStorageError
    target = PersonAuthorizationTarget()

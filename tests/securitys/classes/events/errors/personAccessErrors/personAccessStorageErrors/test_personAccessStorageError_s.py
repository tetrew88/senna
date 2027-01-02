"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.personAccessStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessStorageError
    target = PersonAccessTarget()

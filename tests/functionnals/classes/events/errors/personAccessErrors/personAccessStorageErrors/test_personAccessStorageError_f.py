"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.personAccessStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessStorageError
    target = PersonAccessTarget()

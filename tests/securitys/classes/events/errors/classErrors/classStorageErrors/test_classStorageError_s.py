"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.classStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassStorageError
    target = MainClassTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.classStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassStorageError
    target = MainClassTarget()

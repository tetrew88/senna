"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.elementStorageStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageStorageError
    target = ElementStorageTarget()
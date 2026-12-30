"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.elementStorageStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageStorageError
    target = ElementStorageTarget()
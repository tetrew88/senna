"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.elementStorageOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageOperationError
    target = ElementStorageTarget()